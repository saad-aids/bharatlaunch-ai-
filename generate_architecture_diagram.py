"""
Generate BharatLaunch AI Architecture Diagram
"""
from diagrams import Diagram, Cluster, Edge
from diagrams.aws.compute import Lambda
from diagrams.aws.integration import StepFunctions
from diagrams.aws.network import APIGateway
from diagrams.aws.database import Dynamodb
from diagrams.aws.storage import S3
from diagrams.aws.analytics import Elasticsearch
from diagrams.aws.ml import SagemakerModel
from diagrams.aws.management import Cloudwatch
from diagrams.onprem.client import User

with Diagram("BharatLaunch AI - Sovereign Startup Engine", 
             filename="bharatlaunch_architecture", 
             show=False,
             direction="TB"):
    
    developer = User("Indian Developer")
    
    with Cluster("API Layer"):
        api_gateway = APIGateway("API Gateway")
    
    with Cluster("Language Processing"):
        voice_lambda = Lambda("Voice Intake\nLambda")
        bhashini = Lambda("Bhashini API\nIntegration")
    
    with Cluster("Orchestration Layer"):
        orchestrator = Lambda("Orchestrator\nLambda")
        step_functions = StepFunctions("Workflow\nState Machine")
    
    with Cluster("Multi-Agent Layer (Amazon Bedrock)"):
        pm_agent = SagemakerModel("PM Agent\n(Requirements)")
        architect_agent = SagemakerModel("Architect Agent\n(Design)")
        compliance_agent = SagemakerModel("Compliance\nAuditor")
    
    with Cluster("Knowledge & Context"):
        opensearch = Elasticsearch("Vector Store\n(OpenSearch)")
        s3_patterns = S3("Code Patterns\n& Templates")
    
    with Cluster("State Management"):
        dynamodb = Dynamodb("Workflow State\n& Metrics")
        s3_docs = S3("Documents\n(requirements,\ndesign, tasks)")
    
    with Cluster("Code Generation"):
        cdk_gen = Lambda("CDK Code\nGenerator")
        test_gen = Lambda("Test\nGenerator")
    
    with Cluster("Monitoring"):
        cloudwatch = Cloudwatch("CloudWatch\nLogs & Metrics")
    
    # User interactions
    developer >> Edge(label="Voice Input\n(Hindi/Tamil)") >> api_gateway
    api_gateway >> voice_lambda
    
    # Voice processing
    voice_lambda >> Edge(label="Transcribe") >> bhashini
    bhashini >> Edge(label="Structured\nRequirements") >> orchestrator
    
    # Orchestration flow
    orchestrator >> step_functions
    step_functions >> Edge(label="1. Generate\nRequirements") >> pm_agent
    step_functions >> Edge(label="2. Generate\nDesign") >> architect_agent
    step_functions >> Edge(label="3. Audit\nCompliance") >> compliance_agent
    
    # Agent context enrichment
    pm_agent >> Edge(label="Query\nPatterns") >> opensearch
    architect_agent >> Edge(label="Query\nPatterns") >> opensearch
    compliance_agent >> Edge(label="Query\nRules") >> opensearch
    opensearch >> s3_patterns
    
    # State persistence
    orchestrator >> Edge(label="Save State") >> dynamodb
    pm_agent >> Edge(label="requirements.md") >> s3_docs
    architect_agent >> Edge(label="design.md") >> s3_docs
    compliance_agent >> Edge(label="compliance\nreport") >> s3_docs
    
    # Code generation
    s3_docs >> Edge(label="Approved\nSpecs") >> cdk_gen
    s3_docs >> Edge(label="Approved\nSpecs") >> test_gen
    
    # Monitoring
    voice_lambda >> cloudwatch
    orchestrator >> cloudwatch
    pm_agent >> cloudwatch
    architect_agent >> cloudwatch
    compliance_agent >> cloudwatch

print("Architecture diagram generated: bharatlaunch_architecture.png")
