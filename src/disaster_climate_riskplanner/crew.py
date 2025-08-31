from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from crewai.knowledge.source.pdf_knowledge_source import PDFKnowledgeSource
import os

# Create PDF knowledge source with correct path
def get_pdf_knowledge_source():
    """Create PDF knowledge source with proper path resolution"""
    try:
        # Try to get the current working directory
        cwd = os.getcwd()
        pdf_path = os.path.join(cwd, "knowledge", "2025-SCP.pdf")
        
        # If file exists, create the knowledge source
        if os.path.exists(pdf_path):
            return PDFKnowledgeSource(file_paths=[pdf_path])
        else:
            print(f"Warning: PDF file not found at {pdf_path}")
            return None
    except Exception as e:
        print(f"Warning: Could not create knowledge source: {e}")
        return None

@CrewBase
class DisasterClimateRiskplanner():
    """DisasterClimateRiskplanner crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    #  configuring agents and tasks from the crew config file
    @agent
    def risk_researcher(self) -> Agent:
        # Create PDF knowledge source with proper path
        pdf_source = get_pdf_knowledge_source()
        
        agent_config = {
            'config': self.agents_config['risk_researcher'], # type: ignore[index]
            'verbose': True
        }
        
        # Add knowledge source if available
        if pdf_source:
            agent_config['knowledge_sources'] = [pdf_source]
        
        return Agent(**agent_config)

    @agent
    def vulnerability_assessor(self) -> Agent:
        return Agent(
            config=self.agents_config['vulnerability_assessor'], # type: ignore[index]
            verbose=True
        )
    
    @agent
    def adaptation_planner(self) -> Agent:
        return Agent(
            config=self.agents_config['adaptation_planner'], # type: ignore[index]
            verbose=True
        )
    
    @agent
    def disaster_risk_reporter(self) -> Agent:
        return Agent(
            config=self.agents_config['disaster_risk_reporter'], # type: ignore[index]
            verbose=True
        )


    @task
    def collect_risk_data(self) -> Task:
        return Task(
            config=self.tasks_config['collect_risk_data'], # type: ignore[index]
        )

    @task
    def assess_vulnerability(self) -> Task:
        return Task(
            config=self.tasks_config['assess_vulnerability'], # type: ignore[index]
        )
    
    @task
    def plan_adaptation_strategies(self) -> Task:
        return Task(
            config=self.tasks_config['plan_adaptation_strategies'], # type: ignore[index]
        )
    
    @task
    def compile_final_report(self) -> Task:
        return Task(
            config=self.tasks_config['compile_final_report'], # type: ignore[index]
            output_file='report.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the DisasterClimateRiskplanner crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/concepts/Process/
        )
