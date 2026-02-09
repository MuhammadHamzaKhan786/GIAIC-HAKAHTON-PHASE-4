from fastapi import APIRouter, Depends, HTTPException, status, Body
from sqlmodel import Session, select
from typing import List, Optional
from uuid import UUID
import uuid
from datetime import datetime
import re

from backend.src.database import get_session
from backend.src.auth.auth_bearer import get_current_user_from_token
from backend.src.models import (
    Conversation,
    ConversationCreate,
    ConversationRead,
    Message,
    MessageCreate,
    MessageRead,
    User,
    Task,
    TaskCreate
)

router = APIRouter()

def parse_task_command(message: str) -> dict:
    """
    Parse user message to extract task commands.
    
    Supported patterns:
    - "add task <title>" / "create task <title>" / "new task <title>"
    - "list tasks" / "show tasks" / "what are my tasks"
    - "complete task <id or title>" / "done task <id or title>"
    - "delete task <id or title>" / "remove task <id or title>"
    - "update task <id or title> to <new_title>"
    """
    message_lower = message.lower().strip()
    
    # Add task patterns
    add_patterns = [
        r'^(?:add|create|new)\s+task\s+(.+)$',
        r'^add\s+(.+)$',
        r'^create\s+(.+)$',
        r'^new\s+(.+)$',
    ]
    for pattern in add_patterns:
        match = re.match(pattern, message_lower)
        if match:
            title = match.group(1).strip()
            # Clean up the title (remove quotes, extra whitespace)
            title = re.sub(r'["\'`]', '', title)
            return {"action": "add", "title": title}
    
    # List tasks patterns
    list_patterns = [
        r'^(?:list|show|get)\s+(?:my\s+)?tasks?$',
        r'^what\s+(?:are\s+)?my\s+tasks?$',
        r'^show\s+(?:me\s+)?my\s+tasks?$',
        r'^tasks?$',
    ]
    if any(re.match(p, message_lower) for p in list_patterns):
        return {"action": "list"}
    
    # Complete task patterns
    complete_patterns = [
        r'^(?:complete|done|finish)\s+(?:task\s+)?(.+)$',
        r'^mark\s+(.+?)\s+(?:as\s+)?(?:complete|done)$',
    ]
    for pattern in complete_patterns:
        match = re.match(pattern, message_lower)
        if match:
            identifier = match.group(1).strip()
            return {"action": "complete", "identifier": identifier}
    
    # Delete task patterns
    delete_patterns = [
        r'^(?:delete|remove|delete)\s+(?:task\s+)?(.+)$',
    ]
    for pattern in delete_patterns:
        match = re.match(pattern, message_lower)
        if match:
            identifier = match.group(1).strip()
            return {"action": "delete", "identifier": identifier}
    
    # Update task patterns
    update_patterns = [
        r'^(?:update|edit|change|modify)\s+(?:task\s+)?(.+?)\s+(?:to\s+|as\s+)(.+)$',
        r'^rename\s+(.+?)\s+(?:to\s+|as\s+)(.+)$',
    ]
    for pattern in update_patterns:
        match = re.match(pattern, message_lower)
        if match:
            identifier = match.group(1).strip()
            new_title = match.group(2).strip()
            return {"action": "update", "identifier": identifier, "new_title": new_title}
    
    return {"action": "chat", "message": message}


@router.post("/{user_id}/chat", response_model=dict)
async def chat_endpoint(
    user_id: UUID,
    message: str = Body(..., embed=False),
    conversation_id: Optional[UUID] = Body(None, embed=False),
    current_user: dict = Depends(get_current_user_from_token),
    session: Session = Depends(get_session)
):
    """
    Main chat endpoint that handles conversation between user and AI assistant.
    Also handles task management commands.

    Args:
        user_id: UUID of the authenticated user (extracted from JWT)
        message: The message content from the user
        conversation_id: Optional conversation ID (creates new if not provided)
        current_user: Current authenticated user data
        session: Database session

    Returns:
        dict containing conversation_id and assistant response
    """
    # Extract user_id from JWT token and verify it matches the path parameter
    token_user_id = current_user.get("sub")

    if not token_user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="No user ID found in token"
        )

    if str(token_user_id) != str(user_id):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"User ID mismatch. Path: {user_id}, Token: {token_user_id}"
        )

    # Validate input message
    if not message or not message.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Message cannot be empty"
        )

    # Find or create conversation
    conversation = None
    if conversation_id:
        conversation = session.exec(
            select(Conversation)
            .where(Conversation.id == conversation_id)
            .where(Conversation.user_id == user_id)
        ).first()

    if not conversation:
        conversation = Conversation(user_id=user_id)
        session.add(conversation)
        session.commit()
        session.refresh(conversation)

    # Store the user's message
    user_message = Message(
        role="user",
        content=message,
        conversation_id=conversation.id,
        user_id=user_id
    )
    session.add(user_message)
    session.commit()
    session.refresh(user_message)

    # Parse and execute task commands
    command = parse_task_command(message)
    response = ""
    tool_calls = []

    if command["action"] == "add":
        # Add a new task
        task = Task(
            title=command["title"],
            user_id=user_id,
            completed=False
        )
        session.add(task)
        session.commit()
        session.refresh(task)
        response = f"✅ I've added a new task: \"{command['title']}\""
        tool_calls = [{"type": "add_task", "task_id": str(task.id)}]

    elif command["action"] == "list":
        # List all tasks
        tasks = session.exec(
            select(Task)
            .where(Task.user_id == user_id)
            .order_by(Task.created_at)
        ).all()
        
        if not tasks:
            response = "You don't have any tasks yet. Add one with \"add task <title>\"!"
        else:
            pending_tasks = [t for t in tasks if not t.completed]
            completed_tasks = [t for t in tasks if t.completed]
            
            response = "📋 Your tasks:\n\n"
            if pending_tasks:
                response += "**Pending:**\n"
                for i, task in enumerate(pending_tasks, 1):
                    response += f"{i}. {task.title}\n"
            else:
                response += "No pending tasks.\n"
            
            if completed_tasks:
                response += "\n**Completed:**\n"
                for i, task in enumerate(completed_tasks, 1):
                    response += f"✅ {task.title}\n"

    elif command["action"] == "complete":
        # Mark a task as complete
        identifier = command["identifier"]
        
        # Try to find by ID first
        try:
            task_id = UUID(identifier)
            task = session.exec(
                select(Task)
                .where(Task.id == task_id)
                .where(Task.user_id == user_id)
            ).first()
        except ValueError:
            # Find by title (partial match)
            task = session.exec(
                select(Task)
                .where(Task.user_id == user_id)
                .where(Task.title.contains(identifier))
            ).first()
        
        if task:
            task.completed = True
            task.updated_at = datetime.utcnow()
            session.commit()
            response = f"✅ Task completed: \"{task.title}\""
            tool_calls = [{"type": "complete_task", "task_id": str(task.id)}]
        else:
            response = f"❌ Task not found: \"{identifier}\""

    elif command["action"] == "delete":
        # Delete a task
        identifier = command["identifier"]
        
        try:
            task_id = UUID(identifier)
            task = session.exec(
                select(Task)
                .where(Task.id == task_id)
                .where(Task.user_id == user_id)
            ).first()
        except ValueError:
            task = session.exec(
                select(Task)
                .where(Task.user_id == user_id)
                .where(Task.title.contains(identifier))
            ).first()
        
        if task:
            task_title = task.title
            session.delete(task)
            session.commit()
            response = f"🗑️ Task deleted: \"{task_title}\""
            tool_calls = [{"type": "delete_task", "task_id": str(task.id)}]
        else:
            response = f"❌ Task not found: \"{identifier}\""

    elif command["action"] == "update":
        # Update a task
        identifier = command["identifier"]
        new_title = command["new_title"]
        
        try:
            task_id = UUID(identifier)
            task = session.exec(
                select(Task)
                .where(Task.id == task_id)
                .where(Task.user_id == user_id)
            ).first()
        except ValueError:
            task = session.exec(
                select(Task)
                .where(Task.user_id == user_id)
                .where(Task.title.contains(identifier))
            ).first()
        
        if task:
            old_title = task.title
            task.title = new_title
            task.updated_at = datetime.utcnow()
            session.commit()
            response = f"✏️ Task updated from \"{old_title}\" to \"{new_title}\""
            tool_calls = [{"type": "update_task", "task_id": str(task.id)}]
        else:
            response = f"❌ Task not found: \"{identifier}\""

    else:
        # General chat response
        response = f"I received your message: \"{message}\"\n\nI can help you manage tasks. Try:\n- \"add task <title>\"\n- \"list tasks\"\n- \"complete task <id or title>\"\n- \"delete task <id or title>\"\n- \"update task <id or title> to <new title>\""

    # Store the assistant's response
    assistant_message = Message(
        role="assistant",
        content=response,
        conversation_id=conversation.id,
        user_id=user_id
    )
    session.add(assistant_message)
    session.commit()
    session.refresh(assistant_message)

    # Return the response with conversation_id and tool calls
    return {
        "conversation_id": str(conversation.id),
        "response": response,
        "tool_calls": tool_calls
    }
