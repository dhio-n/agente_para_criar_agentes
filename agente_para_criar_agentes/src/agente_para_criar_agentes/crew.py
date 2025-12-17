from dotenv import load_dotenv
_ = load_dotenv()
import agentops
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

agentops.init()

@CrewBase
class AgenteParaCriarAgentes():
    """AgenteParaCriarAgentes crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Agents para criação de sistemas CrewAI
    @agent
    def analista_sistemas(self) -> Agent:
        return Agent(
            config=self.agents_config['analista_sistemas'], # type: ignore[index]
            verbose=True
        )

    @agent
    def especialista_agents(self) -> Agent:
        return Agent(
            config=self.agents_config['especialista_agents'], # type: ignore[index]
            verbose=True
        )

    @agent
    def especialista_tasks(self) -> Agent:
        return Agent(
            config=self.agents_config['especialista_tasks'], # type: ignore[index]
            verbose=True
            
        )

    @agent
    def desenvolvedor_configuracao(self) -> Agent:
        return Agent(
            config=self.agents_config['desenvolvedor_configuracao'], # type: ignore[index]
            verbose=True
        )

    @agent
    def engenheiro_crewai(self) -> Agent:
        return Agent(
            config=self.agents_config['engenheiro_crewai'], # type: ignore[index]
            verbose=True
        )

    # Tasks para criação de sistemas CrewAI
    @task
    def analisar_sistema(self) -> Task:
        return Task(
            config=self.tasks_config['analisar_sistema'], # type: ignore[index]
        )

    @task
    def especificar_agents(self) -> Task:
        return Task(
            config=self.tasks_config['especificar_agents'], # type: ignore[index]
        )

    @task
    def definir_tasks(self) -> Task:
        return Task(
            config=self.tasks_config['definir_tasks'], # type: ignore[index]
            context=[self.analisar_sistema()]
        )

    @task
    def criar_agents_yaml(self) -> Task:
        return Task(
            config=self.tasks_config['criar_agents_yaml'], # type: ignore[index]
            context=[self.especificar_agents(), self.analisar_sistema()],
            output_file='output/agents.yaml'
           
        )

    @task
    def criar_tasks_yaml(self) -> Task:
        return Task(
            config=self.tasks_config['criar_tasks_yaml'], # type: ignore[index]
            context=[self.especificar_agents(), self.analisar_sistema(), self.definir_tasks() ],
            output_file='output/tasks.yaml'
            
        )

    @task
    def implementar_crew_py(self) -> Task:
        return Task(
            config=self.tasks_config['implementar_crew_py'], # type: ignore[index]
            context=[self.especificar_agents(), self.analisar_sistema(), self.definir_tasks(), self.criar_agents_yaml() ],
            output_file='output/crew.py'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the AgenteParaCriarAgentes crew"""
        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )