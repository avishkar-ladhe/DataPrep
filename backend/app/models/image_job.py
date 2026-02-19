# from sqlalchemy import Column, Integer, String, DateTime, JSON, ForeignKey, Text, Enum, Float
# from sqlalchemy.orm import relationship
# from sqlalchemy.sql import func
# import enum
# from app.database import Base


# class ImageJobStatus(str, enum.Enum):
#     pending = "pending"
#     running = "running"
#     done = "done"
#     error = "error"


# class ImageJob(Base):
#     __tablename__ = "image_jobs"

#     id = Column(Integer, primary_key=True, index=True)
#     dataset_id = Column(Integer, ForeignKey("datasets.id"), nullable=False)
#     owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)

#     status = Column(Enum(ImageJobStatus), default=ImageJobStatus.pending)
#     progress = Column(Integer, default=0)

#     pipeline_config = Column(JSON, nullable=True)
#     stage_results = Column(JSON, nullable=True)
#     output_csv_path = Column(String, nullable=True)

#     error_message = Column(Text, nullable=True)

#     owner = relationship("User", back_populates="image_jobs")
#     dataset = relationship("Dataset", back_populates="image_jobs")

#     created_at = Column(DateTime(timezone=True), server_default=func.now())
#     updated_at = Column(DateTime(timezone=True), onupdate=func.now())


# from sqlalchemy import Column, Integer, String, DateTime, JSON, ForeignKey, Text, Enum, Float
# from sqlalchemy.orm import relationship
# from sqlalchemy.sql import func
# import enum
# from app.database import Base


# class ImageJobStatus(str, enum.Enum):
#     pending = "pending"
#     running = "running"
#     done = "done"
#     error = "error"


# class ImageJob(Base):
#     __tablename__ = "image_jobs"

#     id = Column(Integer, primary_key=True, index=True)
#     dataset_id = Column(Integer, ForeignKey("datasets.id"), nullable=False)
#     owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)

#     status = Column(Enum(ImageJobStatus), default=ImageJobStatus.pending)
#     progress = Column(Integer, default=0)

#     pipeline_config = Column(JSON, nullable=True)
#     stage_results = Column(JSON, nullable=True)
#     output_csv_path = Column(String, nullable=True)

#     # --- NEW FIELDS ---
#     extracted_text = Column(JSON, nullable=True)
#     structured_output = Column(JSON, nullable=True)
#     confidence_score = Column(Float, nullable=True)
#     processing_logs = Column(JSON, nullable=True)

#     error_message = Column(Text, nullable=True)

#     owner = relationship("User", back_populates="image_jobs")
#     dataset = relationship("Dataset", back_populates="image_jobs")

#     created_at = Column(DateTime(timezone=True), server_default=func.now())
#     updated_at = Column(DateTime(timezone=True), onupdate=func.now())


from sqlalchemy import Column, Integer, String, DateTime, JSON, ForeignKey, Text, Enum, Float
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from app.database import Base


class ImageJobStatus(str, enum.Enum):
    pending = "pending"
    running = "running"
    done = "done"
    error = "error"


class ImageJob(Base):
    __tablename__ = "image_jobs"

    id = Column(Integer, primary_key=True, index=True)
    dataset_id = Column(Integer, ForeignKey("datasets.id"), nullable=False)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    status = Column(Enum(ImageJobStatus), default=ImageJobStatus.pending)
    progress = Column(Integer, default=0)

    pipeline_config = Column(JSON, nullable=True)
    stage_results = Column(JSON, nullable=True)
    output_csv_path = Column(String, nullable=True)

    # OCR / Document Intelligence
    extracted_text = Column(JSON, nullable=True)
    structured_output = Column(JSON, nullable=True)
    confidence_score = Column(Float, nullable=True)
    processing_logs = Column(JSON, nullable=True)

    document_type = Column(String, nullable=True)
    ocr_engine = Column(String, nullable=True)
    processing_time_ms = Column(Integer, nullable=True)
    quality_score = Column(Float, nullable=True)
    searchable_text = Column(Text, nullable=True)

    error_message = Column(Text, nullable=True)

    owner = relationship("User", back_populates="image_jobs")
    dataset = relationship("Dataset", back_populates="image_jobs")

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
