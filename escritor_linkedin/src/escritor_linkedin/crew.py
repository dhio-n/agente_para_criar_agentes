from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from crewai_tools import SerperDevTool, ScrapeWebsiteTool, FileWriterTool
from .tools.file_writer_utf8 import FileWriterUTF8Tool

# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

serper = SerperDevTool()
scrape = ScrapeWebsiteTool()
salvar = FileWriterUTF8Tool()




@CrewBase
class EscritorLinkedin():
    """EscritorLinkedin crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def pesquisador_agent(self):
        return Agent(
            config=self.agents_config["pesquisador_agent"],
            tools = [serper],
            verbose = True
                
            )
        
    @agent
    def planejador_agent(self):
        return Agent(config=self.agents_config["planejador_agent"], 
                    tools = [scrape],
                    verbose=True)
    
    @agent
    def escritor_agent(self):
        return Agent(config=self.agents_config["escritor_agent"], verbose=True)
    
    @agent
    def revisor_agent(self):
        return Agent(config=self.agents_config["revisor_agent"], verbose=True)



    @task
    def pesquisar(self):
        return Task(config=self.tasks_config["pesquisar"])

    
    @task
    def planejar_roteiro(self):
        return Task(config=self.tasks_config["planejar_roteiro"])

    
    @task
    def escrever_artigo(self):
        return Task(config=self.tasks_config["escrever_artigo"],
                     context=[self.pesquisar()])

   

    @task
    def revisar_artigo(self):
        return Task(config=self.tasks_config["revisar_artigo"],
                    context=[self.pesquisar(), self.planejar_roteiro()]
                    
                    )
    
    
    @task
    def salvar_conteudo(self):
        return Task(config=self.tasks_config["salvar_conteudo"],
                    tools = [salvar])



    @crew
    def crew(self) -> Crew:
        """Creates the EscritorLinkedin crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
