"""
BharatLaunch AI Architecture Diagram
Simplified version using available diagrams components
"""
from diagrams import Diagram, Cluster, Edge
from diagrams.aws.compute import Lambda
from diagrams.aws.integration import StepFunctions
from diagrams.aws.network import APIGateway
from diagrams.aws.database import Dynamodb
from diagrams.aws.storage import S3
from diagrams.aws.ml import SagemakerModel
from diagrams.aws.management import Cloudwatch
from diagrams.onprem.client import User

with Diagram("BharatLaunch AI Architecture", 
             filename="bharatlaunch_ai_architecture", 
             show=False,
             direction="LR",
             graph_attr={"fontsize": "12", "bgcolor": "white"}):
    
    # User
    developer = User("Indian\nDeveloper")
    
    # API Layer
    with Cluster("API Layer"):
        api = APIGateway("API Gateway")
    
    # Processing Layer
    with Cluster("Voice Processing"):
        voice_lambda = Lambda("Voice Intake")
        bhashini = Lambda("Bhashini API")
    
    # Orchestration
    with Cluster("Orchestration"):
        orchestrator = Lambda("Orchestrator")
        step_fn = StepFunctions("Workflow\nState Machine")
    
    # AI Agents
    with Cluster("Amazon Bedrock Agents"):
        pm = SagemakerModel("PM Agent")
        architect = SagemakerModel("Architect Agent")
        compliance = SagemakerModel("Compliance\nAuditor")
    
    # Storage
    with Cluster("Data & State"):
        db = Dynamodb("Workflow State")
        docs = S3("Documents")
        patterns = S3("Code Patterns")
    
    # Code Generation
    with Cluster("Code Generation"):
        cdk_gen = Lambda("CDK Generator")
        test_gen = Lambda("Test Generator")
    
    # Monitoring
    logs = Cloudwatch("CloudWatch")
    
    # Flow
    developer >> Edge(label="Voice\n(Hindi/Tamil)") >> api
    api >> voice_lambda >> bhashini
    bhashini >> Edge(label="Structured\nRequirements") >> orchestrator
    
    orchestrator >> step_fn
    step_fn >> Edge(label="1") >> pm
    step_fn >> Edge(label="2") >> architect
    step_fn >> Edge(label="3") >> compliance
    
    pm >> Edge(label="requirements.md") >> docs
    architect >> Edge(label="design.md") >> docs
    compliance >> Edge(label="report") >> docs
    
    [pm, architect, compliance] >> Edge(label="query") >> patterns
    
    orchestrator >> db
    docs >> Edge(label="approved") >> cdk_gen
    docs >> Edge(label="approved") >> test_gen
    
    [voice_lambda, orchestrator, pm, architect, compliance] >> logs

print("✓ Architecture diagram generated: bharatlaunch_ai_architecture.png")
