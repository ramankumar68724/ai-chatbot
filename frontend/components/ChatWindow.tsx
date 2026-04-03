import ChatMessage from "./ChatMessage"

type Message = {
  role:"user"|"assistant"
  content:string
}

type Props = {
  messages:Message[]
}

export default function ChatWindow({messages}:Props){

  return(

    <div
      style={{
        flex:1,
        overflowY:"auto",
        padding:20,
        background:"#f5f5f5"
      }}
    >

      {messages.map((m,i)=>(
        <ChatMessage
          key={i}
          role={m.role}
          content={m.content}
        />
      ))}

    </div>

  )
}