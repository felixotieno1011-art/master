const WebSocket = require('ws');

const wss = new WebSocket.Server({ port: 8080 });

wss.on('connection', (ws) => {
  console.log('Client connected');

  ws.send('Welcome to the real-time chat!');

  ws.on('message', (message) => {
    console.log(`Received: ${message}`);
    // Broadcast the message to all connected clients
    wss.clients.forEach((client) => {
      if (client.readyState === WebSocket.OPEN) {
        client.send(`User says: ${message}`);
      }
    });
  });
});

console.log('WebSocket server running on ws://localhost:8080');
