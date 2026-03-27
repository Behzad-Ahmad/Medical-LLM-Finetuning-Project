import streamlit as st
import ollama

# Set up the page configuration
st.set_page_config(page_title="Local LLM Chat", page_icon="🤖")

# Initialize conversation history in the session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar panel for conversation history and controls
with st.sidebar:
    st.title("Conversation Controls")
    st.write("Manage your chat session below.")
    
    # Reset button to clear history
    if st.button("Reset Conversation"):
        st.session_state.messages = []
        st.success("Conversation history cleared.")

# Main interface layout
st.title("Local LLM Interface")
st.write("Ask questions to the locally installed Llama 3 model.")

# Display existing conversation history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Text input box for user queries
user_query = st.chat_input("Enter your prompt here...")

if user_query:
    # Display the user query
    with st.chat_message("user"):
        st.markdown(user_query)
    
    # Save user query to history
    st.session_state.messages.append({"role": "user", "content": user_query})

    # Display the model response
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_response = ""
        
        try:
            # Stream the response from the Ollama backend
            for chunk in ollama.chat(
                model='llama3',
                messages=[{'role': m['role'], 'content': m['content']} for m in st.session_state.messages],
                stream=True
            ):
                full_response += chunk['message']['content']
                response_placeholder.markdown(full_response + "▌")
            
            # Finalize the displayed text
            response_placeholder.markdown(full_response)
            
            # Save the model response to history
            st.session_state.messages.append({"role": "assistant", "content": full_response})
            
        except Exception as e:
            st.error(f"Error connecting to Ollama. Ensure it is running. Details: {e}")