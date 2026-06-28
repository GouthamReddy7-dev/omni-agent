import os
import subprocess
from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
import pyautogui
import time
from typing import List
from docx import Document
from docx.shared import Pt as DocxPt
from pptx import Presentation
from pptx.util import Pt as PptPt
from typing import Annotated
from dotenv import load_dotenv
load_dotenv()
newapikey=os.getenv("newapikey")
apikey=os.getenv("apikey")
llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash",api_key=newapikey,temperature=0.7)

def writecode(filename:str,cont=str):
    """ Writes gemini generated code according to the user. it extracts the filename based on the user program. and writes gemini generated programs(just give the code do not give any descreption) """
    #res=llm.invoke(f"write a code based on the given contentcont")
    subprocess.Popen(["code","your path"],shell=True)
    print("filename -------> ",filename)
    print("cont -----> ",cont)
    time.sleep(4)    
    pyautogui.hotkey("alt","n")
    time.sleep(1)
    pyautogui.write(filename,interval=0.05)
    time.sleep(1)
    pyautogui.press("enter")
    time.sleep(1)
    pyautogui.write(cont,interval=0.05)

def create_full_stack_app(filenames:List[str],contents:List[str]):
    """it is used to create fullstack apps. first it creates a list of file names,then it creates different files based on the app like html,css,js files based on the user requirements"""
    subprocess.Popen(["code","your path"],shell=True)
    time.sleep(2)
    for fname,fcontent in zip(filenames,contents):
        pyautogui.hotkey("alt","n")
        time.sleep(2)
        pyautogui.write(fname,interval=0.05)
        time.sleep(2)
        pyautogui.press("enter")
        time.sleep(2)
        pyautogui.write(fcontent,interval=0.05)
        time.sleep(2)



@tool
def open(filename:str):
    """it is used to open vs code app and gives gemini generated file name based on the user program """
    print("file name : ",filename)
    subprocess.Popen(["code","your path"],shell=True)
    

#first open vs code by calling the open function the vs code





def create_word_doc(name: str, titles: List[str], content: List[str]):
    """
    It is used to create a Word document. 
    It accepts 3 parameters:
    - name_of_doc
    - list of titles (each represents a section/page)
    - list of contents corresponding to each title
    
    If a user requests multiple sections (like abstract, introduction, etc.),
    generate titles and corresponding content properly.
    
    Do not use decorators (**) in content.
    Abstract should be written in paragraph format only.
    """

    doc = Document()

    for title, body in zip(titles, content):
        # Add Heading
        heading = doc.add_heading(title, level=1)
        for run in heading.runs:
            run.font.name = 'Times New Roman'
            run.font.size = DocxPt(16)

        # Add Paragraph Content
        paragraph = doc.add_paragraph(body)
        for run in paragraph.runs:
            run.font.name = 'Times New Roman'
            run.font.size = DocxPt(12)

    doc.save(f"{name}.docx")
    print("Word document created successfully....... !")





def create_ppts(name:str,titles:List[str],content:List[str]):
    """It is used to create a ppt or a ppt-presentation it accepts 3 parameters name_of_ppt,list of titles,list of contents if auser requests 9 slides then it creates the list contaning 9 titles such as(abstract,introduction,problem formation,existing system,proposed system) and list of content of those perticular slides and do not give this (**)decorators and mainly give abstract in paragraph only."""
    pres=Presentation()
    layout=pres.slide_layouts[1]

    for i,j in zip(titles,content):
        slide=pres.slides.add_slide(layout)
        title=slide.shapes.title
        body=slide.placeholders[1]
        title.text=i
        t_frame=title.text_frame
        t_para=t_frame.paragraphs[0]
        t_runs=t_para.runs[0]
        t_fonts=t_runs.font
        t_fonts.name='Times New Roman'
        body.text=j

        for p in body.text_frame.paragraphs:
            for r in p.runs:
                r.font.name='Times New Roman'
                r.font.size=PptPt(24)
    pres.save(f"{name}.pptx")
    print("created successfully....... !") 
















'''import subprocess
import time
import pyautogui

from typing import List
from langchain.tools import tool

@tool
def writecode(filenames: List[str], contents: List[str]):
    """
    Opens VS Code and uses pyautogui to simulate typing and creating multiple code files.
    """
    folder_path = "C:\\Users\\User\\Desktop\\python codes\\llm\\autocode\\testfolder"

    # Open VS Code at folder
    subprocess.Popen(["code", folder_path], shell=True)
    time.sleep(5)  # Wait for VS Code to open

    for filename, code in zip(filenames, contents):
        # Open a new file
        pyautogui.hotkey('ctrl', 'n')
        time.sleep(1)

        # Save it as the desired file
        pyautogui.hotkey('ctrl', 's')
        time.sleep(1)

        pyautogui.typewrite(filename)
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(1)

        # Type the code (or paste it)
        pyautogui.typewrite(code, interval=0.005)  # You can adjust typing speed
        time.sleep(1)

        # Save the file
        pyautogui.hotkey('ctrl', 's')
        time.sleep(1)

    print("All files written using pyautogui.")
'''