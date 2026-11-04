from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from typing import TypedDict
from dotenv import load_dotenv


load_dotenv()

model = ChatOpenAI(
    model='gpt-4o-mini'
)


class BlogState(TypedDict):
    title : str
    outline: str
    content: str
    

def create_outline(state: BlogState) -> BlogState:

    # fetch title
    title = state['title']

    # call llm gen outline
    prompt = f'Generate a detailed outline for a blog on the topic - {title}'
    outline = model.invoke(prompt).content

    # update state
    state['outline'] = outline

    return state

def create_blog(state: BlogState) -> BlogState:

    # fetch outline
    outline = state['outline']

    # call llm gen content
    prompt = f'Generate a detailed blog based on the following outline - {outline}'
    content = model.invoke(prompt).content

    # update state
    state['content'] = content

    return state

graph = StateGraph(BlogState)

graph.add_node("create_outline", create_outline)
graph.add_node("create_blog", create_blog)

graph.add_edge(START, "create_outline")
graph.add_edge("create_outline", "create_blog")
graph.add_edge("create_blog", END)

workflow = graph.compile()

initial_state = {'title': 'Affect of AI on IT industry in India'}

final_state = workflow.invoke(initial_state)

print(final_state)

