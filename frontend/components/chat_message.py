
# import streamlit as st


# def display_message(role: str, content: str):
#     """
#     Display a chat message.

#     role: user or assistant
#     content: message text
#     """

#     with st.chat_message(role):
#         st.markdown(content)


# def display_sources(sources: list):
#     """
#     Display source documents used by RAG.
#     """

#     if not sources:
#         return

#     with st.expander("📚 View Sources"):
#         for source in sources:
#             if isinstance(source, dict):
#                 source_name = source.get("source", "Unknown source")
#                 page_number = source.get("page_number")

#                 if page_number is not None:
#                     st.write(f"📄 {source_name} — Page {page_number}")
#                 else:
#                     st.write(f"📄 {source_name}")
#             else:
#                 st.write(str(source))
