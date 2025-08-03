from src.states.blogstate import BlogState

class BlogNode:
    """
    A class that represents a blog node.
    """

    def __init__(self,llm):
        self.llm=llm
        

    def title_creation(self,state:BlogState):
        """
        Creates a title for the blog post.
        """
        if "topic" in state and state["topic"]:
            topic = state["topic"]
            prompt=f"""
            You are an expert blog content creator.
            Use Markdown formatting. Generate a blog title for the {topic}. This title should be creative and SEO friendly.
            """


        system_message=prompt.format(topic=state["topic"])
        response=self.llm.invoke(system_message)
        return {"blog":{"title":response.content}}
    
    def content_generation(self,state:BlogState):
        """
        Generates the content for the blog post.
        """
        if "topic" in state and state["topic"]:
            topic = state["topic"]
            prompt=f"""
            You are an expert blog content creator.
            Use Markdown formatting. Generate a detailed blog content with detailed breakdown for the {topic}. This content should be creative and SEO friendly.
            """

        system_message=prompt.format(topic=state["topic"])
        response=self.llm.invoke(system_message)
        return {"blog":{"title": state['blog']['title'], "content":response.content}}