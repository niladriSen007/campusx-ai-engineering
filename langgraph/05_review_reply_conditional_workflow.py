from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from typing import TypedDict, Literal
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()

model = ChatOpenAI(model='gpt-4o-mini')


class SentimentSchema(BaseModel):
    sentiment: Literal["positive", "negative"] = Field(
        description="The sentiment of the review")


class DiagnosisSchema(BaseModel):
    issue_type: Literal["UX", "Performance", "Bug", "Support", "Other"] = Field(
        description='The category of issue mentioned in the review')
    tone: Literal["angry", "frustrated", "disappointed", "calm"] = Field(
        description='The emotional tone expressed by the user')
    urgency: Literal["low", "medium", "high"] = Field(
        description='How urgent or critical the issue appears to be')


sentiment_structured_model = model.with_structured_output(SentimentSchema)
diagnosis_structured_model = model.with_structured_output(DiagnosisSchema)


class ReviewState(TypedDict):
    review: str
    sentiment: Literal["positive", "negative"] 
    diagnosis: dict
    response: str


def analyze_sentiment(state: ReviewState) -> dict:
    prompt = f'For the following review find out the sentiment \n {state["review"]}'
    structured_model_response = sentiment_structured_model.invoke(prompt)

    return {
        "sentiment": structured_model_response.sentiment
    }


def check_after_sentiment(state: ReviewState) -> str:
    if state["sentiment"] == "negative":
        return "run_diagnosis"
    return "positive_response"


def run_diagnosis(state: ReviewState) -> dict:
    prompt = f"""Diagnose this negative review:\n\n{state['review']}\n"
    "Return issue_type, tone, and urgency."""
    response = diagnosis_structured_model.invoke(prompt)

    return {'diagnosis': response.model_dump()}


def negative_response(state: ReviewState):

    diagnosis = state['diagnosis']

    prompt = f"""You are a support assistant.
    The user had a '{diagnosis['issue_type']}' issue, sounded '{diagnosis['tone']}', and marked urgency as '{diagnosis['urgency']}'.
    Write an empathetic, helpful resolution message.
    """
    response = model.invoke(prompt).content

    return {'response': response}


def positive_response(state: ReviewState) -> dict:
    prompt = f"""Write a warm thank-you message in response to this review:
    \n\n\"{state['review']}\"\n
    Also, kindly ask the user to leave feedback on our website."""

    response = model.invoke(prompt).content

    return {'response': response}


graph = StateGraph(ReviewState)

graph.add_node('analyze_sentiment', analyze_sentiment)
graph.add_node('positive_response', positive_response)
graph.add_node('run_diagnosis', run_diagnosis)
graph.add_node('negative_response', negative_response)

graph.add_edge(START, 'analyze_sentiment')

graph.add_conditional_edges('analyze_sentiment', check_after_sentiment)

graph.add_edge('positive_response', END)

graph.add_edge('run_diagnosis', 'negative_response')
graph.add_edge('negative_response', END)

workflow = graph.compile()

# initial_state = {
#     'review': "I’ve been trying to log in for over an hour now, and the app keeps freezing on the authentication screen. I even tried reinstalling it, but no luck. This kind of bug is unacceptable, especially when it affects basic functionality."
# }
initial_state = {
    "review" : "Your app is very good and very smooth"
}

final_result = workflow.invoke(initial_state)
print(final_result)
