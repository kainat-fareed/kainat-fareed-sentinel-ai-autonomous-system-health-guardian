from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent

from sentinel_project.tools.custom_tool import (
    DatabaseTool,
    LogTool,
    KnowledgeBaseTool,
    CommandTool
)

from sentinel_project.config.llm import llm


@CrewBase
class SentinelProject:
    """Sentinel AI Monitoring Crew"""

    agents: list[BaseAgent]
    tasks: list[Task]

    # -----------------------------
    # Agents
    # -----------------------------

    @agent
    def monitor_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["monitor_agent"],
            tools=[LogTool()],
            verbose=True,
            llm = llm
        )

    @agent
    def diagnostician_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["diagnostician_agent"],
            tools=[KnowledgeBaseTool()],
            verbose=True,
            llm = llm
        )

    @agent
    def remediation_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["remediation_agent"],
            tools=[CommandTool()],
            verbose=True,
            llm = llm

        )

    @agent
    def data_intelligence_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["data_intelligence_agent"],
            tools=[DatabaseTool()],
            verbose=True,
            llm = llm
        )

    # -----------------------------
    # Tasks
    # -----------------------------

    @task
    def monitor_task(self) -> Task:
        return Task(
            config=self.tasks_config["monitor_task"]
        )

    @task
    def diagnosis_task(self) -> Task:
        return Task(
            config=self.tasks_config["diagnosis_task"]
        )

    @task
    def remediation_task(self) -> Task:
        return Task(
            config=self.tasks_config["remediation_task"]
        )

    @task
    def database_query_task(self) -> Task:
        return Task(
            config=self.tasks_config["database_query_task"]
        )

    # -----------------------------
    # Crew
    # -----------------------------

    @crew
    def crew(self) -> Crew:
        """Creates the Sentinel crew."""

        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            memory=True,
            planning=True,
        )