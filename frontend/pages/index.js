
import { useEffect, useRef } from "react";

export default function Home() {
  const ws = useRef(null);

  useEffect(() => {
    ws.current = new WebSocket("ws://localhost:8000/ws/demo");

    ws.current.onmessage = (e) => {
      console.log("Received:", e.data);
    };
  }, []);

  const send = () => {
    ws.current.send(JSON.stringify({ type: "chat", msg: "Hello" }));
  };

  return (
    <div style={{ padding: 20 }}>
      <h1>Mentor Platform 10/10</h1>
      <button onClick={send}>Send Message</button>
    </div>
  );
}
