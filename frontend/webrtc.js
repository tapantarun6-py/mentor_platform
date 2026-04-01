
// Basic WebRTC setup (frontend)
const pc = new RTCPeerConnection();

navigator.mediaDevices.getUserMedia({ video: true, audio: true })
.then(stream => {
  stream.getTracks().forEach(track => pc.addTrack(track, stream));
});

// Send offer via WebSocket
async function createOffer(ws) {
  const offer = await pc.createOffer();
  await pc.setLocalDescription(offer);
  ws.send(JSON.stringify({ type: "offer", sdp: offer }));
}
