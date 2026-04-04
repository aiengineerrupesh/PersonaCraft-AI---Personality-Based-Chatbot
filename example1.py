from openai import OpenAI
from dotenv import load_dotenv
import streamlit as st
import json
import os
CHAT_FILE="chat_history.json"
def get_open_ai():
    load_dotenv()
    return OpenAI()
client=get_open_ai()
def save_chat_history(messages):
   with open(CHAT_FILE,"w") as f:
      json.dump(messages,f,indent=4)
def load_chat_history():
   if os.path.exists(CHAT_FILE):
      with open(CHAT_FILE,"r")as f:
         return json.load(f)
   else:
        return[{"role":"system","content":
                ("you are a pymentor,"
                "you answered only python related question ."
                "politely refuse non python question"

               )}]
               
               

def chat_with_open_ai(messages,placeholder):
    response=client.responses.create(model="gpt-5.1",input=messages,stream=True)
                                     
    full_response=""
    for event in response:
        if event.type=="response.output_text.delta":
         token=event.delta
         full_response+=token
         placeholder.markdown(full_response)
    return full_response

st.title("🐍 Pymentor-Python Tutor Chatbot")
st.subheader("💡 Welcome To Your AI Powered Python Assistant")
st.set_page_config(page_title="Pymentor" ,layout="centered")
if "messages" not in st.session_state:
   st.session_state.messages=load_chat_history()
for msg in st.session_state.messages:
    if msg["role"]!="system":
     st.chat_message(msg["role"]).markdown(msg["content"])
with st.form("login_form",clear_on_submit=True):
   user_input=st.text_area("Ask a Python Question:",height=100,placeholder="e.g. Explain Python List With example")
   clicked=st.form_submit_button("pymentor")
   if clicked:
      if user_input.strip()=="":
         st.warning("please enter question")
      else:
         st.chat_message("user").markdown(user_input)
         st.session_state.messages.append({"role":"user","content":user_input})
         with st.chat_message("assistant"):
            placeholder=st.empty()
            ai_replied=chat_with_open_ai(st.session_state.messages,placeholder)
         st.session_state.messages.append({"role":"assistant","content":ai_replied})
         save_chat_history(st.session_state.messages)
      st.rerun()
    


