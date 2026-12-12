
# import streamlit as st
# import uuid


# def render_sidebar():

#     with st.sidebar:
#         st.title("🎧 TechStore Support")

#         st.write(
#             "Your AI-powered customer support assistant."
#         )

#         st.divider()

#         st.subheader("Customer Details")

#         customer_email = st.text_input(
#             "Registered Email",
#             value=st.session_state.customer_email,
#             placeholder="Enter your registered email"
#         )

#         st.session_state.customer_email = customer_email.strip()

#         st.divider()

#         st.caption("Session ID")
#         st.code(st.session_state.session_id)

#         if st.button("New Conversation", use_container_width=True):
#             st.session_state.session_id = str(uuid.uuid4())
#             st.session_state.messages = []
#             st.rerun()

#         st.divider()

#         st.caption("TechStore AI Customer Support")
#         st.caption("Powered by LangGraph, RAG & FastAPI")
