"""
AI Journal Summarizer - Flask Backend Application

This is the main Flask application file that provides the backend API
for the AI Journal Summarizer web application.
"""

from flask import Flask, jsonify
from flask_cors import CORS
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import os
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error

# Load environment variables from .env file
load_dotenv()

# Initialize Flask application
app = Flask(__name__)

# Configure CORS to allow requests from the frontend (React app)
# This is essential for cross-origin requests between frontend and backend
CORS(app, origins=["http://localhost:5173"])  # Vite default port is 5173

# Database configuration using environment variables
# These values should be set in your .env file
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_USER = os.getenv('DB_USER', 'root')
DB_PASSWORD = os.getenv('DB_PASSWORD', '')
DB_NAME = os.getenv('DB_NAME', 'journal_ai')
DB_PORT = os.getenv('DB_PORT', '3306')

# Create database connection string for SQLAlchemy
DATABASE_URL = f"mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# SQLAlchemy setup
Base = declarative_base()
engine = None
SessionLocal = None

def init_database():
    """
    Initialize database connection and create tables if they don't exist.
    This function will be called when the application starts.
    """
    global engine, SessionLocal
    
    try:
        # Create SQLAlchemy engine
        engine = create_engine(DATABASE_URL, echo=True)
        
        # Create session factory
        SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
        
        # Test database connection
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            print("✅ Database connection successful!")
            
        # TODO: Create database tables here when models are added
        # Base.metadata.create_all(bind=engine)
        
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        print("Make sure MySQL server is running and credentials are correct in .env file")

def get_db():
    """
    Dependency function to get database session.
    Use this function in your route handlers to interact with the database.
    
    Example usage:
    db = get_db()
    try:
        # Your database operations here
        pass
    finally:
        db.close()
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# TODO: Add your database models here
# Example:
# class JournalEntry(Base):
#     __tablename__ = "journal_entries"
#     
#     id = Column(Integer, primary_key=True, index=True)
#     title = Column(String(255), nullable=False)
#     content = Column(Text, nullable=False)
#     created_at = Column(DateTime, default=datetime.utcnow)
#     updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

@app.route('/api/hello', methods=['GET'])
def hello():
    """
    Simple hello endpoint to test backend-frontend communication.
    
    Returns:
        JSON response with a greeting message
    """
    return jsonify({
        "message": "Hello from the backend!",
        "status": "success",
        "app": "AI Journal Summarizer"
    })

# TODO: Add more API endpoints here
# Example endpoints you might want to add:
# 
# @app.route('/api/journal-entries', methods=['GET'])
# def get_journal_entries():
#     """Get all journal entries for the user"""
#     pass
#
# @app.route('/api/journal-entries', methods=['POST'])
# def create_journal_entry():
#     """Create a new journal entry"""
#     pass
#
# @app.route('/api/journal-entries/<int:entry_id>/summary', methods=['GET'])
# def get_entry_summary(entry_id):
#     """Get AI-generated summary for a specific journal entry"""
#     pass

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    # Initialize database connection when the app starts
    init_database()
    
    # Run the Flask development server
    # Debug mode is enabled for development
    app.run(debug=True, host='0.0.0.0', port=5000)