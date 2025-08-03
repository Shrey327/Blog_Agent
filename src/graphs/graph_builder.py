from langgraph.graph import StateGraph, START, END
from src.llms.groqllm import GroqLLM
from src.states.blogstate import BlogState
from src.nodes.blog_node import BlogNode

class GraphBuilder:
    def __init__(self,llm):
        self.llm = llm
        self.graph = StateGraph(BlogState)

    def build_topic_graph(self):
        """
        Builds the graph to generate blogs based on the topic.
        """
        self.blog_node=BlogNode(self.llm)
        ## Nodes

        self.graph.add_node("title_creation",self.blog_node.title_creation)
        self.graph.add_node("content_generation",self.blog_node.content_generation)
        

        ## Edges

        self.graph.add_edge(START, "title_creation")
        self.graph.add_edge("title_creation", "content_generation")
        self.graph.add_edge("content_generation", END)

        return self.graph
    
    def setup_graph(self, usecase="topic"):
        """
        Setup the graph based on the usecase.
        
        Args:
            usecase (str): The type of graph to build. Currently supports "topic".
            
        Returns:
            Compiled graph ready for invocation.
        """
        if usecase == "topic":
            self.build_topic_graph()
        else:
            # Default to topic graph if usecase is not recognized
            self.build_topic_graph()
        
        return self.graph.compile()