import { useState, useEffect, useRef } from "react";
import { MessageCircle, X, FileText } from "lucide-react";

import api from "../api/api";
import mlApi from "../api/mlApi";

function LangChainChatbotWidget() {
  const [isOpen, setIsOpen] = useState(false);
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const [conversationId, setConversationId] = useState(null);

  const messagesEndRef = useRef(null);
  const requestIdRef = useRef(0);

  // 1. Auto-scroll to latest message
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages, loading]);

  // 2. Send message
  async function handleSend() {
    if (!message.trim() || loading) return;

    const userMessage = message.trim();
    const currentRequestId = ++requestIdRef.current;

    setMessages((prev) => [
      ...prev,
      {
        role: "user",
        content: userMessage,
      },
    ]);

    setMessage("");
    setLoading(true);

    try {
      // ------------------------------------------
      // STEP 1: CLASSIFY HR QUERY
      // ------------------------------------------

      let predictedCategory;

      try {
        const classificationResponse = await mlApi.post("/predict", {
          query: userMessage,
        });

        if (requestIdRef.current !== currentRequestId) return;

        predictedCategory = classificationResponse.data.predicted_category;

        if (!predictedCategory) {
          throw new Error("Category was not returned by ML API.");
        }

        // Display classification result immediately
        setMessages((prev) => [
          ...prev,
          {
            role: "classification",
            content: predictedCategory,
          },
        ]);
      } catch (classificationError) {
        if (requestIdRef.current !== currentRequestId) return;

        console.error("HR Classification API Error:", classificationError);

        const errorMessage =
          classificationError.response?.data?.detail ||
          classificationError.message ||
          "Unable to classify the HR query.";

        setMessages((prev) => [
          ...prev,
          {
            role: "assistant",
            content: `HR classification failed: ${errorMessage}`,
          },
        ]);

        return;
      }

      // ------------------------------------------
      // STEP 2: PREPARE LANGCHAIN REQUEST
      // ------------------------------------------

      const requestData = {
        message: userMessage,
        employee_id: 1,
      };

      if (conversationId) {
        requestData.conversation_id = conversationId;
      }

      // ------------------------------------------
      // STEP 3: CALL LANGCHAIN RAG API
      // ------------------------------------------

      try {
        const response = await api.post("/chat-langchain/", requestData);

        if (requestIdRef.current !== currentRequestId) return;

        // Save conversation ID
        setConversationId(response.data.conversation_id);

        // Extract answer and sources
        const answer = response.data.answer;

        const hasRelevantContext = response.data.has_relevant_context ?? false;

        const sources = hasRelevantContext ? response.data.sources || [] : [];

        // ------------------------------------------
        // STEP 4: DISPLAY ASSISTANT RESPONSE
        // ------------------------------------------

        setMessages((prev) => [
          ...prev,
          {
            role: "assistant",
            content: answer,
            category: predictedCategory,
            sources: sources,
            has_relevant_context: hasRelevantContext,
          },
        ]);
      } catch (ragError) {
        if (requestIdRef.current !== currentRequestId) return;

        console.error("LangChain RAG API Error:", ragError);

        const errorMessage =
          ragError.response?.data?.detail ||
          "Unable to generate an answer from HR documents.";

        // Classification result remains visible
        setMessages((prev) => [
          ...prev,
          {
            role: "assistant",
            content: `Your query was classified as ${predictedCategory}, but the AI answer could not be generated. ${errorMessage}`,
          },
        ]);
      }
    } finally {
      if (requestIdRef.current === currentRequestId) {
        setLoading(false);
      }
    }
  }

  // 3. Close chatbot
  function handleCloseChat() {
    requestIdRef.current += 1;

    setIsOpen(false);
    setMessages([]);
    setMessage("");
    setConversationId(null);
    setLoading(false);
  }

  // 4. Render chatbot
  return (
    <div className="chatbot-widget">
      {isOpen ? (
        <div className="chatbot-window">
          {/* Chat Header */}
          <div className="chatbot-header">
            <div>
              <h3>PeopleSphere AI</h3>
              <span>Employee Assistant</span>
            </div>

            <button onClick={handleCloseChat}>
              <X size={24} />
            </button>
          </div>

          {/* Chat Body */}
          <div className="chatbot-body">
            {messages.map((msg, index) => (
              <div
                key={index}
                className={msg.role === "user" ? "user-message" : "bot-message"}
              >
                {/* Classification Result */}
                {msg.role === "classification" ? (
                  <div className="classification-result">
                    <strong>Detected HR Category:</strong>
                    <span>{msg.content}</span>
                  </div>
                ) : (
                  <div>{msg.content}</div>
                )}

                {/* Source Citations */}
                {msg.role === "assistant" &&
                  msg.has_relevant_context === true &&
                  msg.sources?.length > 0 && (
                    <div className="chatbot-sources">
                      <strong>Sources</strong>

                      <ul>
                        {[
                          ...new Set(
                            msg.sources
                              .map((source) => source.source)
                              .filter(Boolean),
                          ),
                        ].map((source, sourceIndex) => (
                          <li key={sourceIndex}>
                            <FileText size={14} />
                            <span>{source}</span>
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
              </div>
            ))}

            {/* Loading Indicator */}
            {loading && (
              <div className="bot-message">
                Classifying query and generating answer...
              </div>
            )}

            <div ref={messagesEndRef} />
          </div>

          {/* Chat Input */}
          <div className="chatbot-input">
            <input
              type="text"
              placeholder="Ask me anything..."
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === "Enter") {
                  handleSend();
                }
              }}
            />

            <button
              type="button"
              onClick={handleSend}
              disabled={loading || !message.trim()}
            >
              ➤
            </button>
          </div>
        </div>
      ) : (
        <button className="chatbot-toggle" onClick={() => setIsOpen(true)}>
          <MessageCircle size={27} />
          <span>Chat with AI</span>
        </button>
      )}
    </div>
  );
}

export default LangChainChatbotWidget;
