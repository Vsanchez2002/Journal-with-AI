import { useState, useEffect } from 'react'
import axios from 'axios'
import './App.css'

function App() {
  // State to store the message received from the backend
  const [message, setMessage] = useState('')
  // State to track loading status
  const [loading, setLoading] = useState(true)
  // State to track any errors
  const [error, setError] = useState(null)

  // useEffect hook to make API call when component mounts
  useEffect(() => {
    // Function to fetch data from the backend
    const fetchMessage = async () => {
      try {
        setLoading(true)
        setError(null)
        
        // Make API call to the Flask backend
        // The backend should be running on http://localhost:5000
        const response = await axios.get('http://localhost:5000/api/hello')
        
        // Extract the message from the response
        setMessage(response.data.message)
        
        console.log('✅ Successfully connected to backend:', response.data)
      } catch (err) {
        // Handle any errors that occur during the API call
        console.error('❌ Error connecting to backend:', err)
        setError('Failed to connect to backend. Make sure the Flask server is running on port 5000.')
      } finally {
        setLoading(false)
      }
    }

    // Call the function to fetch data
    fetchMessage()
  }, []) // Empty dependency array means this runs once when component mounts

  return (
    <div className="App">
      <header className="App-header">
        <h1> Write your Legacy </h1>
        <p>A web application for writing and summarizing journal entries with AI</p>
        
        <div className="connection-status">
          <h2>Backend Connection Test</h2>
          
          {loading && (
            <div className="loading">
              <p>🔄 Connecting to backend...</p>
            </div>
          )}
          
          {error && (
            <div className="error">
              <p>❌ {error}</p>
              <p>Please ensure:</p>
              <ul>
                <li>Flask backend is running (python app.py)</li>
                <li>Backend is accessible at http://localhost:5000</li>
                <li>CORS is properly configured</li>
              </ul>
            </div>
          )}
          
          {!loading && !error && message && (
            <div className="success">
              <p>✅ <strong>Message from server:</strong> {message}</p>
              <p>🎉 Frontend and backend are successfully connected!</p>
            </div>
          )}
        </div>
        
        <div className="next-steps">
          <h3>🛠️ Next Steps for Development</h3>
          <ul>
            <li>✅ Frontend-Backend communication established</li>
            <li>📝 Add journal entry creation form</li>
            <li>💾 Implement database models and storage</li>
            <li>🤖 Integrate AI summarization features</li>
            <li>👤 Add user authentication</li>
          </ul>
        </div>
      </header>
    </div>
  )
}

export default App
