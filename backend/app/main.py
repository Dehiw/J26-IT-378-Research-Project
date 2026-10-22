
import utils.clients
import utils.http_session
import utils.transport
import utils.session
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.firebase.firebase_config import db
from app.routes.auth import router as auth_router
from app.routes.apiary import router as apiary_router
from app.routes.wild_bee_report import router as wild_bee_router
from app.routes.IT23183186_environment import router as environment_router
from app.routes.IT23183186_image_inference import router as image_inference_router
from app.services.IT23183186_image_model_service import ImageModelService
from app.routes.IT23136274_colony_health import router as colony_health_router
from app.services.IT23136274_colony_health_service import ColonyHealthModelService
from app.routes.IT23185302_bee_detection import router as bee_detection_router
from app.services.IT23185302_bee_detection_service import BeeDetectionService


@asynccontextmanager
async def lifespan(application: FastAPI):
    image_models = ImageModelService()
    image_models.load_once()
    application.state.image_model_service = image_models
    colony_health_model = ColonyHealthModelService()
    colony_health_model.load_once()
    application.state.colony_health_model_service = colony_health_model
    bee_detection = BeeDetectionService()
    bee_detection.load_once()
    application.state.bee_detection_service = bee_detection
    yield
from app.routes.sensor_data import router as sensor_data_router
from app.routes.acoustic import router as acoustic_router

app = FastAPI(
    title="Smart Beehive API",
    version="1.0.0",
    lifespan=lifespan,
)

# Enable CORS for Flutter mobile, web, and emulator clients
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Authentication & Setup endpoints
app.include_router(auth_router, prefix="/api/v1")
app.include_router(apiary_router, prefix="/api/v1")
app.include_router(wild_bee_router, prefix="/api/v1")
app.include_router(environment_router, prefix="/api/v1")
app.include_router(image_inference_router, prefix="/api/v1")
app.include_router(sensor_data_router, prefix="/api/v1")
app.include_router(acoustic_router, prefix="/api/v1")
app.include_router(colony_health_router, prefix="/api/v1")
app.include_router(bee_detection_router, prefix="/api/v1")

@app.get("/")
def home():
    return {
        "message": "Smart Beehive backend is running"
    }

@app.get("/firebase-test")
def firebase_test():
    doc_ref = db.collection("test").document("connection")
    doc_ref.set({
        "status": "connected"
    })

    return {
        "message": "Firestore connected successfully"
    }
