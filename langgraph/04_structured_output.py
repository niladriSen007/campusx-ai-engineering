from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated
from pydantic import BaseModel, Field
import operator


load_dotenv()

model = ChatOpenAI(model="gpt-4o-mini")


class EvaluationSchema(BaseModel):
    feedback: str = Field(description="Detailed feedback for the essay")
    score: int = Field(
        description="Score for the essay within 10", ge=0, le=10)


structured_model = model.with_structured_output(EvaluationSchema)

essay = """
    The Impact of AI on the IT Industry in India\n\n---\n\n#### I. Introduction\n   - **A. Definition of AI**\n     - Brief overview of Artificial Intelligence\n     - Different types of AI: Narrow AI vs. General AI\n   - **B. Importance of AI in Modern Business**\n     - Role of AI in transforming industries\n     - Growing significance of AI globally\n   - **C. Purpose of the Blog**\n     - Exploring thespecific effects of AI on the IT industry in India\n\n#### II. Overview of the IT Industry in India\n   - **A. Historical Context**\n     - Growth of the IT sector in India over the past two decades\n     - Key milestones and contributions tothe economy\n   - **B. Current Landscape**\n     - Leading companies and startups in the Indian IT ecosystem\n     - Employment statistics and contributions to GDP\n\n#### III. AI Integration in the Indian IT Sector \n   - **A. Adoption Rates**\n     - Current statistics on AI adoption within the industry\n     - Comparison with global adoption rates\n   - **B. Key Areas of AI Usage**\n     - Software development and automation\n     - Data management and analytics\n     - Cybersecurity enhancements\n     - Customer service: chatbots and virtual assistants\n     - Cloud computing and AI services\n\n#### IV. Benefits of AI for the IT Industry\n   - **A. Increased Efficiency and Productivity**\n     - Streamlining of workflows\n     - Reduction in operational costs\n   - **B. Enhanced Decision-Making**\n     - AI-driven data analysis and forecasting\n     - Real-time insights for strategic planning\n   - **C. Innovation and New Services**\n     - Development of AI-based products and solutions\n     - Opportunities for new business models\n   - **D. Competitive Advantage**\n     - Positioning Indian IT firms on a global scale\n     - Ability to handle complex and large-scale projects\n\n#### V. Challenges and Risks Associated with AI Implementation\n   - **A. Skill Shortages**\n     - Demand for AI specialists vs. current workforce capabilities\n     - Importance of upskilling and reskilling employees\n   - **B. Ethical Concerns**\n- Data privacy issues and AI ethics\n     - Impacts of automation on employment\n   - **C. Infrastructure Requirements**\n     - Need for advanced technological infrastructure\n     - Challenges faced by smaller firms\n   - **D. Regulatory Hurdles**\n     - Understanding and adapting to evolving AI regulations\n     - Government's role in facilitating AI growth\n\n#### VI. Future Prospects of AI in the Indian IT Industry\n   - **A. Potential Growth Areas**\n     - Emerging technologies like machine learning, deep learning, and natural language processing\n     - Expansion into sectors like healthcare, finance, and e-commerce\n   - **B. Government Initiatives and Support**\n     - Programs designed to promote AI research and development\n     - Collaborations between government and private sector\n   - **C. Global Collaboration and Competition**\n     - India's role in global AI landscape\n     - Potential partnerships with international firms\n\n#### VII. Conclusion\n   - **A. Recap of AI's Impact**\n     - Summary of key benefits, challenges, and future potentials\n   - **B. The Importance of Transitioning to an AI-Driven Paradigm**\n     - Emphasizing the need for adaptation and innovation\n- **C. Call to Action**\n     - Encourage readers to consider how they or their businesses can embrace AI technologies\n\n#### VIII. References\n   - List of sources for statistics, case studies, and articles cited within the blog.\n\n--- \n\nThis outline provides a comprehensive framework for discussing the multifaceted impact of AI on the IT industry in India. Each section offers opportunities for in-depth exploration of specific topics, making the content informative and engaging for readers interested in technology and industry trends.", 'content': "# The Impact of AI on the IT Industry in India\n\n## I. Introduction\n\n### A. Definition of AI\nArtificial Intelligence (AI) refers to the simulation of human intelligence processes by machines, particularly computer systems. These processes include learning (the acquisition of information and rules for using it), reasoning (using rules to reach approximate or definite conclusions), and self-correction. AI can be categorized into two main types: Narrow AI, which is designed and trained for specific tasks, and General AI, with the ability to understand, learn, and apply intelligence across a broad range of tasks.\n\n### B. Importance of AI in Modern Business\nAI is revolutionizing various industries, presenting opportunities for efficiency gains and new product development. As a crucial pillar of digital transformation, AI supports businesses in leveraging vast amounts of data for enhanced decision-making, automating routine tasks, and personalizing customer experiences. Its significance is increasingly recognized globally as market leaders invest heavily in AI technologies to remain competitive.\n\n### C. Purpose of the Blog\nThis blog aims to explore the specific effects of AI on the IT industry in India, examining both the transformative benefits and the challenges faced by organizations as they integrate AI into their operations.\n\n## II. Overview of the IT Industry in India\n\n### A. Historical Context\nThe Indian IT sector has experienced remarkable growth over the past two decades. Starting in the late 1990s with the advent of software services outsourcing, the industry has significantly evolved. Key milestones include the rise of software giants like Infosys and TCS, which have positioned India as a global IT hub, contributing substantially to the country’s GDP.\n\n### B. Current Landscape\nToday, India boasts a vibrant IT ecosystem featuring a mix of established companies, innovative startups, and a skilled workforce. The industry accounts for over 8% of India's GDP and employs around 4.5 million people, with numbers expected to grow as businesses continue to embrace digital transformations.\n\n## III. AI Integration in the Indian IT Sector \n\n### A. Adoption Rates\nThe adoption of AI technologies within India's IT industry is on the rise, with recent studies indicating that around 50% of firms are either using or exploring AI solutions. This adoption rate is on par with global averages, pointing towards a competitive landscape in leveraging AI.\n\n### B. Key Areas of AI Usage\n1. **Software Development and Automation:** Automation tools powered by AI enhance software development efficiency, speeding up the coding and testing processes.\n2. **Data Management and Analytics:** AI algorithms improve data processing and analysis, transforming raw data into actionable insights.\n3. **Cybersecurity Enhancements:** AI-driven security solutions proactively identify and mitigate threats in real time, enhancing overall IT security.\n4. **Customer Service:** Innovations such as chatbots and virtual assistants enhance customer interactions, providing support 24/7 and enabling personalized experiences.\n5. **Cloud Computing and AI Services:** The integration of AI into cloud services allows businesses to harness scalable resources for data storage and processing.\n\n##IV. Benefits of AI for the IT Industry\n\n### A. Increased Efficiency and Productivity\nAI dramatically streamlines workflows by automating mundane tasks, allowing human employees to focus on creative and strategic activities. This efficiencyoften results in a substantial reduction in operational costs.\n\n### B. Enhanced Decision-Making\nAI enhances decision-making through data-driven insights. Machine learning algorithms analyze historical data to forecast trends, providing enterprises with real-time insights that enable informed strategic planning.\n\n### C. Innovation and New Services\nThe rise of AI is fostering innovation, prompting the development of new AI-based products and services. This evolution opens doors to new business models, paving the way for future growth.\n\n### D. Competitive Advantage\nIndian IT firms leverage AI to bolster their competitive edge globally. The ability to handle complex, large-scale projects equips them to compete against international players effectively.\n\n## V. Challenges and Risks Associated with AI Implementation\n\n### A. Skill Shortages\nDespite the increasing demand for AI experts, there is a significant skill gap in the current workforce. It is crucial for companies to invest in upskilling and reskilling initiatives to bridge this gap effectively.\n\n### B. Ethical Concerns\nAI implementation raises ethical issues, particularly regarding data privacy and the potential impact on employment due to increased automation. Businesses must prioritize ethical AI practices to build trust with stakeholders.\n\n### C. Infrastructure Requirements\nAI implementation necessitates robust technological infrastructure. Smaller firms may struggle to meet these requirements, underscoring the importance of equitable access to advanced resources.\n\n### D. Regulatory Hurdles\nWith AI's rapid development, adapting to evolving regulations can be challenging. Government policies will play a crucial role in ensuring that businesses can innovate while maintaining compliance.\n\n## VI. Future Prospects of AI in the Indian IT Industry\n\n### A. Potential Growth Areas\nLooking forward, emerging technologies such as machine learning, deep learning, and natural language processing are set to create new avenues for growth, especially in sectors like healthcare, finance, and e-commerce.\n\n### B. Government Initiatives and Support\nThe Indian government has initiated various programs aimed at promoting AI research and development, fostering collaborations between academia and the private sector to stimulate innovation.\n\n### C. Global Collaboration and Competition\nIndia is increasingly positioning itself in the global AI landscape. Collaborations with international firms will be crucial for knowledge exchange and competitive positioning.\n\n## VII. Conclusion\n\n### A. Recap of AI's Impact\nThe integration of AI in India's IT industry promises numerous benefits, including improved efficiency and innovation, but it also presents challenges such as skill shortages and ethical concerns that must be addressed.\n\n### B. The Importance of Transitioning to an AI-Driven Paradigm\nIt is imperative for businesses to adapt and innovate in order to thrive in an AI-driven economy, ensuring that they remain competitive and relevant.\n\n### C. Call to Action\nAs we move forward into this AI-centric future, readers are encouraged to consider how they or their businesses can embrace AI technologies, leveraging them for maximum impact and success.\n\n## VIII. References\n- Forbes Articles on AI in Business\n- NASSCOM Reports on the Indian IT Industry\n- McKinsey Insights on AI Adoption and Trends\n- Government Publications on AI Policy and Initiatives\n\nThe discourse around AI's impact in India is ever-evolving and crucial for both professionals and businesses. Staying informed and proactive in this landscape will ensure that India not only keeps pace with global advancements but also leads in AI innovation.
"""

prompt = f'Evaluate the language quality of the following essay and provide a feedback and assign a score out of 10 \n {essay}'
# print(structured_model.invoke(prompt))


class UpscState(TypedDict):
    essay_text: str
    language_feedback: str
    clarity_feedback: str
    analysis_feedback: str
    indivitual_score: Annotated[list[int], operator.add]
    avg_score: float


def evaluate_language(state: UpscState) -> dict:
    prompt = f"Evaluate the language quality of the following essay and provide a feedback and assign a score out of 10 \n {state["essay_text"]}"
    structured_model_response = structured_model.invoke(prompt)

    return {
        "language_feedback": structured_model_response.feedback,
        "indivitual_score": [structured_model_response.score],
    }


def evaluate_analysis(state: UpscState) -> dict:
    prompt = f'Evaluate the depth of analysis of the following essay and provide a feedback and assign a score out of 10 \n {state["essay_text"]}'
    structured_model_response = structured_model.invoke(prompt)

    return {
        "analysis_feedback": structured_model_response.feedback,
        "indivitual_score": [structured_model_response.score],
    }


def evaluate_clarity(state: UpscState) -> dict:
    prompt = f'Evaluate the clarity of thought of the following essay and provide a feedback and assign a score out of 10 \n {state["essay_text"]}'
    structured_model_response = structured_model.invoke(prompt)

    return {
        "clarity_feedback": structured_model_response.feedback,
        "indivitual_score": [structured_model_response.score],
    }


def final_evaluation(state: UpscState) -> dict:
    prompt = f'Based on the following feedbacks create a summarized feedback \n language feedback - {state["language_feedback"]} \n depth of analysis feedback - {state["analysis_feedback"]} \n clarity of thought feedback - {state["clarity_feedback"]}'
    overall_feedback = model.invoke(prompt).content

    # avg calculate
    avg_score = sum(state['indivitual_score'])/len(state['indivitual_score'])

    return {'overall_feedback': overall_feedback, 'avg_score': round(avg_score,2)}


graph = StateGraph(UpscState)

graph.add_node('evaluate_language', evaluate_language)
graph.add_node('evaluate_analysis', evaluate_analysis)
graph.add_node('evaluate_clarity', evaluate_clarity)
graph.add_node('final_evaluation', final_evaluation)

# edges
graph.add_edge(START, 'evaluate_language')
graph.add_edge(START, 'evaluate_analysis')
graph.add_edge(START, 'evaluate_clarity')

graph.add_edge('evaluate_language', 'final_evaluation')
graph.add_edge('evaluate_analysis', 'final_evaluation')
graph.add_edge('evaluate_clarity', 'final_evaluation')

graph.add_edge('final_evaluation', END)

workflow = graph.compile()

essay2 = """India and AI Time

Now world change very fast because new tech call Artificial Intel… something (AI). India also want become big in this AI thing. If work hard, India can go top. But if no careful, India go back.

India have many good. We have smart student, many engine-ear, and good IT peoples. Big company like TCS, Infosys, Wipro already use AI. Government also do program “AI for All”. It want AI in farm, doctor place, school and transport.

In farm, AI help farmer know when to put seed, when rain come, how stop bug. In health, AI help doctor see sick early. In school, AI help student learn good. Government office use AI to find bad people and work fast.

But problem come also. First is many villager no have phone or internet. So AI not help them. Second, many people lose job because AI and machine do work. Poor people get more bad.

One more big problem is privacy. AI need big big data. Who take care? India still make data rule. If no strong rule, AI do bad.

India must all people together – govern, school, company and normal people. We teach AI and make sure AI not bad. Also talk to other country and learn from them.

If India use AI good way, we become strong, help poor and make better life. But if only rich use AI, and poor no get, then big bad thing happen.

So, in short, AI time in India have many hope and many danger. We must go right road. AI must help all people, not only some. Then India grow big and world say "good job India"."""

initial_state = {
    'essay_text': essay2
}

final_result = workflow.invoke(initial_state)
print(final_result)
