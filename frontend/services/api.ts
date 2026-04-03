// export async function sendMessageStream(
//   message: string,
//   sessionId:string,
//   onToken: (token: string) => void
// ){

//   const res = await fetch("http://localhost:8000/chat-stream",{
//     method:"POST",
//     headers:{
//       "Content-Type":"application/json"
//     },
//     body:JSON.stringify({message,
//     session_id: sessionId
//     })
//   })

//   if(!res.body){
//     throw new Error("Streaming not supported")
//   }

//   const reader = res.body.getReader()
//   const decoder = new TextDecoder()

//   while(true){

//     const {done,value} = await reader.read()

//     if(done) break

//     const chunk = decoder.decode(value)

//     const cleaned = chunk.replace(/data:/g,"")
//     onToken(cleaned)
//   }
// }


export async function sendMessageStream(
  message: string,
  sessionId: string,
  onToken: (token: string) => void
){

  const res = await fetch("http://localhost:8000/chat-stream", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      message,
      session_id: sessionId
    })
  })

  const reader = res.body?.getReader()
  const decoder = new TextDecoder()

  while(true){

    const {done, value} = await reader!.read()

    if(done) break

    const chunk = decoder.decode(value)

    const lines = chunk.split("\n")

    for(const line of lines){

      if(line.startsWith("data:")){

        const token = line.replace("data:","").trim()

        if(token){
          onToken(token + " ")
        }

      }

    }

  }

}