import os
from langchain.agents import initialize_agent
from langchain.tools import Tool
from langchain.tools import StructuredTool
from systemtools import open,writecode,create_full_stack_app,create_ppts,create_word_doc
from langchain_google_genai import ChatGoogleGenerativeAI
newapikey=os.getenv("newapikey")
apikey=os.getenv("apikey")
def desktopapp():
    tools=[
        Tool.from_function(func=open,name="open",description="it is used to open vs code app and gives the gemini generated file name based on the user's probram "),
        StructuredTool.from_function(func=writecode,name="writecode",description="it extracts which the user wants to generate the code and it also generates the the file name for the code based n the language example: write a code to add two numbers ,then the content is add two numbers (just give the code do not give any descreption)"),
        StructuredTool.from_function(func=create_full_stack_app,name="create fullstack app",description="it is used to create fullstack apps. first it creates a list of file names,then it creates different files based on the app like html,css,js files based on the user requirements (do not give any code descreption just list of file names and list of codes)"),
        StructuredTool.from_function(func=create_ppts,name="create ppts",description="it is used to create a ppt presentation. if a user asks to create a ppt presentation then gemini first gives the name of the ppt,list of the titles of the slide,and then list body content for then respected titles.only give name ,list of titles such as (abstract,introduction,existing system,proposed system,problem formation,etc),list of the body content according to the titles. and do not give this (**)decorators and mainly give abstract in paragraph only. "),
        StructuredTool.from_function(func=create_word_doc,name="create_word_doc",description="It is used to create a Word document (.docx). If a user asks to create a document, then the LLM should provide: 1) name of the document, 2) list of titles (such as abstract, introduction, problem statement, existing system, proposed system, etc), 3) list of body content corresponding to each title. Do not use (**) decorators. Abstract should be written in paragraph format only.")


    ]
    llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash",api_key=newapikey,temperature=0.7)
    agent=initialize_agent(llm=llm,tools=tools,agent="structured-chat-zero-shot-react-description",verbous=True)
    return agent


#first open 'vs code' by calling the open function then