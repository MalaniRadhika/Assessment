from models.chat_message import ChatMessage
from langchain_core.messages import (
    HumanMessage,
    AIMessage
)
def get_chat_history(db, session_id):

    messages = (
        db.query(ChatMessage)
        .filter(ChatMessage.session_id == session_id)
        .order_by(ChatMessage.id.asc())   # 🔥 ADD THIS
        .all()
    )

    return messages

def save_chat_message(
    db,
    session_id,
    role,
    message
):

    db.add(
        ChatMessage(
            session_id=session_id,
            role=role,
            message=message
        )
    )

    db.commit()




def convert_history(
    messages
):

    result = []

    for msg in messages:

        if msg.role == "user":

            result.append(
                HumanMessage(
                    content=msg.message
                )
            )

        else:

            result.append(
                AIMessage(
                    content=msg.message
                )
            )

    return result




def format_history(messages):

    text = ""

    for msg in messages:
        if msg.role == "user":
            text += f"User: {msg.message}\n"
        else:
            text += f"Assistant: {msg.message}\n"

    return text













from models.chat_session import ChatSession
def get_or_create_session(db, body, user):
    session = (
        db.query(ChatSession)
        .filter(
            ChatSession.corpus_id == body.corpus_id,
            ChatSession.user_id == user.id
        )
        .first()
    )

    if not session:
        session = ChatSession(
            corpus_id=body.corpus_id,
            user_id=user.id
        )
        db.add(session)
        db.commit()
        db.refresh(session)

    return session