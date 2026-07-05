from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, String, Text

from .database import Base


class DocumentDB(Base):
    __tablename__ = "documents"

    documentId = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    documentType = Column(String, nullable=False)
    service = Column(String, nullable=False)
    flow = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    contentPreview = Column(Text, nullable=False)
    ingestionStatus = Column(String, nullable=False, default="completed")
    chunkCount = Column(Integer, nullable=False, default=0)
    createdAt = Column(DateTime, default=datetime.utcnow)


class ChunkDB(Base):
    __tablename__ = "chunks"

    chunkId = Column(String, primary_key=True, index=True)
    documentId = Column(String, ForeignKey("documents.documentId"), nullable=False, index=True)
    title = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    documentType = Column(String, nullable=False)
    service = Column(String, nullable=False)
    flow = Column(String, nullable=False)
    createdAt = Column(DateTime, default=datetime.utcnow)


class QuestionAnswerDB(Base):
    __tablename__ = "question_answers"

    answerId = Column(String, primary_key=True, index=True)
    questionId = Column(String, nullable=False, index=True)
    question = Column(Text, nullable=False)
    answer = Column(Text, nullable=False)
    confidence = Column(Float, nullable=False, default=0.0)
    sourcesJson = Column(Text, nullable=False, default="[]")
    createdAt = Column(DateTime, default=datetime.utcnow)


class IncidentAnalysisDB(Base):
    __tablename__ = "incident_analyses"

    analysisId = Column(String, primary_key=True, index=True)

    paymentErrorCode = Column(String, nullable=False)
    service = Column(String, nullable=False)
    flow = Column(String, nullable=False)
    logMessage = Column(Text, nullable=False)
    additionalContext = Column(Text, nullable=True)

    summary = Column(Text, nullable=False)
    parsedLogJson = Column(Text, nullable=False, default="{}")
    paymentErrorCodeInfoJson = Column(Text, nullable=False, default="{}")
    likelyRootCausesJson = Column(Text, nullable=False, default="[]")
    similarIncidentsJson = Column(Text, nullable=False, default="[]")
    suggestedActionsJson = Column(Text, nullable=False, default="[]")
    sourcesJson = Column(Text, nullable=False, default="[]")
    confidence = Column(Float, nullable=False, default=0.0)

    createdAt = Column(DateTime, default=datetime.utcnow)


class TicketDraftDB(Base):
    __tablename__ = "ticket_drafts"

    ticketDraftId = Column(String, primary_key=True, index=True)
    analysisId = Column(String, ForeignKey("incident_analyses.analysisId"), nullable=False, index=True)

    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    impact = Column(Text, nullable=False)
    suggestedInvestigationJson = Column(Text, nullable=False, default="[]")
    labelsJson = Column(Text, nullable=False, default="[]")

    createdAt = Column(DateTime, default=datetime.utcnow)


class FeedbackDB(Base):
    __tablename__ = "feedback"

    feedbackId = Column(String, primary_key=True, index=True)
    targetType = Column(String, nullable=False)
    targetId = Column(String, nullable=False, index=True)
    rating = Column(Integer, nullable=False)
    isHelpful = Column(Boolean, nullable=False)
    comment = Column(Text, nullable=True)

    createdAt = Column(DateTime, default=datetime.utcnow)
