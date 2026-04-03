"use client"

import { useState } from "react"
import { sendMessageStream } from "../../services/api"

import ChatWindow from "../../components/ChatWindow"
import ChatInput from "../../components/ChatInput"

type Message = {
  role:"user"|"assistant"
  content:string
}

export default function ChatPage(){


  const [message,setMessage] = useState("")
  const [messages,setMessages] = useState<Message[]>([])

      const [sessionId] = useState(() => crypto.randomUUID())

  async function handleSend(){

    if(!message) return

    const userMsg:Message={
      role:"user",
      content:message
    }

    setMessages(prev=>[...prev,userMsg])

    setMessage("")

    let aiText=""

    await sendMessageStream(userMsg.content,sessionId,(token)=>{

      aiText+=token

      setMessages(prev=>{

        const updated=[...prev]

        if(updated[updated.length-1]?.role==="assistant"){
          updated[updated.length-1].content=aiText
        }else{
          updated.push({
            role:"assistant",
            content:aiText
          })
        }

        return updated
      })

    })

  }

  return(

    <div
      style={{
        height:"100vh",
        display:"flex",
        flexDirection:"column"
      }}
    >

      <ChatWindow messages={messages}/>

      <ChatInput
        message={message}
        setMessage={setMessage}
        onSend={handleSend}
      />

    </div>

  )

}