import ReactMarkdown from "react-markdown"

type Props = {
  role: "user" | "assistant"
  content: string
}

export default function ChatMessage({role,content}:Props){

  const isUser = role === "user"

  return (
    <div
      style={{
        display:"flex",
        justifyContent:isUser ? "flex-end":"flex-start",
        marginBottom:12
      }}
    >

      <div
        style={{
          maxWidth:"60%",
          padding:"12px",
          borderRadius:"10px",
          background:isUser ? "#007bff":"white",
          color:isUser ? "white":"black",
          boxShadow:"0 2px 6px rgba(0,0,0,0.1)"
        }}
      >

        {isUser
          ? content
          : <ReactMarkdown>{content}</ReactMarkdown>
        }

      </div>

    </div>
  )
}