console.log("app js loaded");

const room=new LivekitClient.Room()

const button=document.getElementById("joinBtn")
button.addEventListener("click",async()=>{
    const name=document.getElementById("name").value
    const response=await fetch("/token")
    const data=await response.json()
    document.getElementById("status").innerText=`connecting...........`
    try {
        room.on("participantConnected",(part)=>{
          console.log("particpants joined",part.identity);
          
        })
        room.on("participantDisconnected",(part)=>{
          console.log("particpants left",part.identity);
          
        })
        await room.connect(
            data.url,
            data.token
        )
        console.log("rooom",room);
        console.log("Room name",room.name);
        
        
    } catch (error) {
        console.error(error)
    }
})