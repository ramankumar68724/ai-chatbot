type Props = {
  message:string
  setMessage:(v:string)=>void
  onSend:()=>void
}

export default function ChatInput({message,setMessage,onSend}:Props){

  return(

    <div
      style={{
        display:"flex",
        gap:10,
        padding:15,
        borderTop:"1px solid #ddd",
        background:"white"
      }}
    >

      <input
        value={message}
        onChange={(e)=>setMessage(e.target.value)}
        placeholder="Ask something..."
        style={{
          flex:1,
          padding:12,
          borderRadius:8,
          border:"1px solid #ccc"
        }}
      />

      <button
        onClick={onSend}
        style={{
          padding:"12px 20px",
          borderRadius:8,
          border:"none",
          background:"#007bff",
          color:"white"
        }}
      >
        Send
      </button>

    </div>

  )
}