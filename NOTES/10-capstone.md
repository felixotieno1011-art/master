## 10.2 Blog with Auth — Phase B DONE ✅

Built a fullstack blog with authentication.
Added a Node.js serverless backend, a Postgres database, and an admin login to the portfolio site.

### Core concepts
- **Static vs Dynamic:** Static serves HTML. Dynamic talks to a backend + DB.
- **Serverless Functions:** Vercel automatically turns `api/*.js` into HTTP endpoints.
- **Bcrypt:** Used to hash the admin password.
- **JWT:** Used to secure the `POST /api/posts` endpoint.
- **Environment Variables:** Used for the database URL and JWT secret.
- **CRUD:** Create (POST), Read (GET), Update (PUT/PATCH), Delete (DELETE).

### The drill (what I actually did)
- Created `api/login.js`, `api/posts.js`, `api/db.js`.
- Connected Prisma Postgres.
- Built a frontend UI (login modal, blog list, admin form).
- Tested `GET` (public) and `POST` (protected).
- Deleted test posts using `psql`.

### Things I saw
- `vercel dev` can be fussy with `.env` files.
- Prisma Postgres accepts standard `postgres://` URLs.
- A frontend is just a window into a backend.

### My own words (locked in)
- Static is a poster. Dynamic is a billboard.
- Auth protects the writer, not the reader.
- Env vars keep secrets safe.
- CRUD is the heartbeat of the web.

### Connection to other topics
- 5.2 (Flask) / 5.4 (Express) — the backend logic.
- 5.6 (Auth) — JWT.
- 6.2 (SQL) — the database queries.
- 7.8 (CI/CD) — Vercel deployment.
- 12.8 (Hashing) — bcrypt.## Blog with Auth — Fullstack Build

### Architecture
- **Frontend:** Vanilla JS (fetch API) on `index.html`.
- **Backend:** Vercel Serverless Functions (`api/login.js`, `api/posts.js`).
- **Database:** Prisma Postgres (cloud).
- **Auth:** Bcrypt hashing + JWT (HS256).

### The Flow
1. User visits `index.html`. Frontend calls `GET /api/posts` and renders the list.
2. Admin clicks "Admin Login", enters password.
3. Backend hashes the password and compares it. If valid, returns a JWT.
4. Frontend saves the JWT in `localStorage`.
5. Admin writes a post. Frontend sends `POST /api/posts` with `Authorization: Bearer <token>`.
6. Backend verifies the JWT. If valid, inserts into Postgres and returns the new post.
7. Frontend refreshes the list.

### Challenges Solved
- **Database Connection:** `vercel dev` wasn't reading `.env.local`, so we created a `.env` file to force the environment variable.
- **Prisma Postgres:** It uses a standard `postgres://` URL (not `prisma://`), so the `pg` library works perfectly.

### Real CRUD
- **Create:** `POST /api/posts` (UI).
- **Read:** `GET /api/posts` (UI).
- **Delete:** `DELETE FROM posts;` (psql).

### Lesson
- A static site is just HTML. A fullstack app needs a backend + database.
- Auth protects the *write* actions, not the *read* actions.
- Environment variables are how you keep secrets out of the code.
## REST API CRUD Drill

### The Architecture
- **Frontend:** N/A for this drill (used `curl`).
- **Backend:** Vercel Serverless Functions.
- **Database:** Prisma Postgres.
- **Auth:** JWT (HS256).

### The Endpoints
- `GET /api/posts` → Returns all posts.
- `GET /api/posts/:id` → Returns one post (not implemented yet, but routed).
- `POST /api/posts` → Creates a post (requires JWT).
- `PUT /api/posts/:id` → Updates a post (requires JWT).
- `DELETE /api/posts/:id` → Deletes a post (requires JWT).

### The Drill (what I actually ran)
1. Logged in to get a JWT token.
2. `POST /api/posts` → Created "My First CRUD Post" (ID 4).
3. `PUT /api/posts/4` → Updated the title to "Updated Title".
4. `DELETE /api/posts/4` → Removed the post from the database.

### Lesson
- REST uses HTTP verbs to define actions.
- URLs are nouns (resources), verbs are actions.
- Dynamic routing (`[id].js`) allows one file to handle many IDs.
- Parameterized queries (`$1`) prevent SQL injection.
- JWTs protect state-changing operations (POST, PUT, DELETE).

## 10.3 REST API CRUD — Phase B DONE ✅

Built a complete CRUD REST API with dynamic routing and JWT protection.
Tested all four HTTP methods using `curl`.

### Core concepts
- **CRUD:** Create, Read, Update, Delete.
- **HTTP Verbs:**
  - `GET` = Read.
  - `POST` = Create.
  - `PUT` / `PATCH` = Update.
  - `DELETE` = Delete.
- **REST:** URLs are nouns (resources), HTTP methods are verbs (actions).
- **Dynamic Routing:** Vercel uses `[id].js` to capture URL parameters.
- **Status Codes:** `200 OK` (success), `201 Created`, `400 Bad Request`, `401 Unauthorized`, `404 Not Found`, `405 Method Not Allowed`.
- **Parameterized Queries:** `$1`, `$2` in SQL prevent injection.

### The drill (what I actually did)
- Created `api/posts/[id].js` to handle updates and deletes.
- Used `PUT /api/posts/4` to change the title.
- Used `DELETE /api/posts/4` to remove the post.
- Verified the database changed (and cleaned up).

### Things I saw
- Vercel routing requires a specific file structure (`[id].js`).
- Without dynamic routing, Vercel returns `404` for `/api/posts/4`.
- A `405` error means the route exists, but the method isn't allowed.
- The `pg` library requires parameterized queries for security.

### My own words (locked in)
- GET reads, POST creates, PUT updates, DELETE removes.
- The URL is the noun; the method is the verb.
- Dynamic routing captures IDs from the URL.
- JWT protects the write operations.
- Always parameterize SQL queries.

### Connection to other topics
- 5.5 (REST API Design) — the theory behind this.
- 5.6 (Auth) — JWT.
- 6.2 (SQL) — the queries.
- 10.2 (Blog with Auth) — the frontend and DB setup.
- 12.15 (Web Hacking) — why parameterized queries matter.
## 10.5 E-commerce Store — Phase B DONE ✅

Learned the architecture of an e-commerce store and applied it to the existing portfolio stack.
Focused on the most critical part: secure payment processing and idempotency.

### Core concepts
- **E-commerce:** Online buying and selling.
- **Catalog:** The list of products (like blog posts).
- **Cart:** A temporary list of items a user wants to buy.
- **Checkout:** The process of converting a cart into a paid order.
- **Payment Gateway:** The service that processes the money (M-Pesa, Stripe).
- **Webhook:** The notification from the gateway saying "Payment successful."
- **Idempotency:** Ensuring a payment is only processed once, even if the webhook fires 10 times.
- **UNIQUE Constraint:** The database rule that rejects duplicate transaction IDs.

### The drill (what I actually did)
- Understood how a product is just a row in a database.
- Analyzed the webhook flow (M-Pesa sending a success message).
- Debugged the idempotency trap (charging the customer twice).
- Designed the fix using `INSERT ... ON CONFLICT DO NOTHING` and a `UNIQUE` transaction ID.

### Things I saw
- Without idempotency, a network glitch means the customer pays twice.
- The database is the final judge. If you try to insert a duplicate ID, it will block you.
- You must check for the transaction ID *before* giving the user the product.

### My own words (locked in)
- E-commerce is just a storefront with a database.
- Webhooks are dangerous because they retry.
- Always use a transaction ID and a UNIQUE constraint.
- If idempotency is broken, customers get charged twice.

### Connection to other topics
- 5.15 (Payment Integration) — the webhook and idempotency drill.
- 6.2 (SQL) — the `UNIQUE` constraint.
- 10.3 (REST API CRUD) — creating orders and products.
- 12.15 (Web Hacking) — attackers can spam webhooks to cause double-charges.
## 10.5 E-commerce Store — Phase B DONE ✅

Learned the architecture of an e-commerce store and applied it to the existing portfolio stack.
Focused on the most critical part: secure payment processing and idempotency.

### Core concepts
- **E-commerce:** Online buying and selling.
- **Catalog:** The list of products (like blog posts).
- **Cart:** A temporary list of items a user wants to buy.
- **Checkout:** The process of converting a cart into a paid order.
- **Payment Gateway:** The service that processes the money (M-Pesa, Stripe).
- **Webhook:** The notification from the gateway saying "Payment successful."
- **Idempotency:** Ensuring a payment is only processed once, even if the webhook fires 10 times.
- **UNIQUE Constraint:** The database rule that rejects duplicate transaction IDs.

### The drill (what I actually did)
- Understood how a product is just a row in a database.
- Analyzed the webhook flow (M-Pesa sending a success message).
- Debugged the idempotency trap (charging the customer twice).
- Designed the fix using `INSERT ... ON CONFLICT DO NOTHING` and a `UNIQUE` transaction ID.

### Things I saw
- Without idempotency, a network glitch means the customer pays twice.
- The database is the final judge. If you try to insert a duplicate ID, it will block you.
- You must check for the transaction ID *before* giving the user the product.

### My own words (locked in)
- E-commerce is just a storefront with a database.
- Webhooks are dangerous because they retry.
- Always use a transaction ID and a UNIQUE constraint.
- If idempotency is broken, customers get charged twice.

### Connection to other topics
- 5.15 (Payment Integration) — the webhook and idempotency drill.
- 6.2 (SQL) — the `UNIQUE` constraint.
- 10.3 (REST API CRUD) — creating orders and products.
- 12.15 (Web Hacking) — attackers can spam webhooks to cause double-charges.	

## Real-Time Chat Drill — WebSockets

### The Problem with HTTP
HTTP is a request-response model. The client asks, the server answers, the connection closes. For a chat app, the client would have to constantly ask "Any new messages?" (Polling). This is slow and wastes battery/data.

### The Solution: WebSockets
A WebSocket is a persistent, two-way connection. The client opens the connection, and it stays open. The server can push data to the client instantly without the client asking.

### The Drill (what I actually did)
- Created `server.js` (Node.js + `ws` library).
- Created `client.js`.
- The client connected, sent a message ("Hello, server!"), and the server broadcasted it back instantly.

### The Output
- Server: `Client connected` → `Received: Hello, server!`
- Client: `Welcome to the real-time chat!` → `User says: Hello, server!`

### Lesson
- HTTP = Letter (request → response → close).
- WebSocket = Phone call (persistent, two-way).
- Chat apps need WebSockets because messages must be instant.

## 10.4 Real-Time Chat — Phase B DONE ✅

Built a real-time WebSocket server and client in Node.js.
Proved the difference between HTTP (request/response) and WebSockets (persistent connection).

### Core concepts
- **HTTP:** Request → Response → Close. (Short-lived).
- **WebSocket:** Persistent, two-way connection. (Long-lived).
- **Polling:** The bad way to do real-time (asking the server every second).
- **WebSocket Handshake:** Starts as an HTTP request, then upgrades to a WebSocket connection.
- **Broadcast:** Sending a message from one client to all connected clients.
- **Cross-Site WebSocket Hijacking (CSWSH):** A security risk when WebSockets don't validate the origin.

### The drill (what I actually did)
- Wrote a Node.js server using the `ws` library.
- Wrote a client that connects and sends a message.
- Watched the server receive the message and broadcast it back instantly.

### Things I saw
- The connection stayed open after the first message.
- The server could push data to the client without a new request.
- The client and server communicated in real-time.

### My own words (locked in)
- HTTP waits for a request. WebSockets are instant.
- WebSockets are a phone call; HTTP is a letter.
- Chat apps need WebSockets because nobody wants to wait for a refresh.
- Security matters: always validate the origin of a WebSocket connection.

### Connection to other topics
- 5.10 (WebSockets) — the theory.
- 4.4 (JavaScript) — the client code.
- 5.4 (Node.js) — the server code.
- 12.15 (Web Hacking) — why origin validation matters.
## Network Monitor — Upgrade

### The Original (Pre-learning)
Built `monitor.py` and `report.py` in the `~/learning` folder before starting the Master TOC.
- Used `subprocess` to run `ping`.
- Used Regex to parse the output.
- Calculated DNS overhead (ping domain - ping IP).
- Logged to a text file.

### The Upgrade (Modern Python)
Rewrote the monitor to use `httpx` instead of `ping`.
- Uses a config list (`TARGETS`) instead of hardcoded IPs.
- Measures real HTTP response time (not just ICMP ping).
- Handles errors gracefully (timeouts, connection refused).
- Saves data to `network_log.json` (machine-readable format).

### The Test Run
- **Google IP (8.8.8.8):** Failed (it's a DNS server, not a web server).
- **Google Domain:** 1259ms (Status 301).
- **My Portfolio:** 551ms (Status 200).

### Lesson
- Ping tests reachability. HTTP tests usability.
- JSON is better than plain text for logs (easier to parse in dashboards).
- Real monitoring requires handling failures (timeouts) gracefully.

## 10.6 Network Monitor — Phase B DONE ✅

Upgraded a pre-learning network monitor script to a modern Python tool.
Learned the difference between ICMP ping and HTTP response time.

### Core concepts
- **Ping (ICMP):** Checks if a server is reachable. Does not mean the web server is working.
- **HTTP GET:** Checks if the web app is actually serving pages.
- **Latency:** The time it takes for a request to travel to the server and back.
- **Status Codes:** 200 (OK), 301 (Redirect), 500 (Server Error).
- **JSON Logging:** Saving data in a format machines can read (for dashboards).
- **Error Handling:** Catching timeouts so the script doesn't crash.

### The drill (what I actually did)
- Reviewed the original `monitor.py` (using `subprocess` and `ping`).
- Wrote `monitor_v2.py` using `httpx` and JSON logging.
- Tested against Google IP, Google Domain, and my Portfolio.
- Saw my portfolio respond in 551ms.

### Things I saw
- `8.8.8.8` doesn't respond to HTTP. It's a DNS server.
- HTTP response time is more useful than ping time for web apps.
- JSON logs are better for automation.

### My own words (locked in)
- Ping tells you if the server is awake. HTTP tells you if the app is working.
- Logs should be JSON for machines, text for humans.
- Always handle timeouts.

### Connection to other topics
- 2.9 (Network Troubleshooting) — the theory.
- 7.12 (Monitoring & Logging) — the practice.
- 12.20 (SIEM) — log analysis.
- 11.4 (SRE) — reliability monitoring.
## Deploy Everything — The Final Deployment

### The Goal
Put all major projects on the live internet.

### What I Deployed
1. **Portfolio Site:** Live on Vercel.
2. **Blog with Auth:** Live on Vercel (with Postgres and Node.js backend).
3. **FelChat Backend:** Live on Render (fixed the memory issue by offloading embeddings to Hugging Face API).
4. **FelChat Android APK:** Built the APK and uploaded it as a GitHub Release (v1.0).

### The APK Release
- Used `gh release create` to publish the APK.
- URL: `https://github.com/felixotieno1011-art/felchat/releases/tag/v1.0`
- Why Releases? Repos are for source code. Releases are for compiled binaries that users can download.

### The Live FelChat URL
- `https://felchat-1.onrender.com/`
- Works on mobile browser and inside the APK.

### Lesson
- Deployment is the final step of development. If it's not live, it's not real.
- GitHub Releases are the professional way to distribute software.
- Memory limits (512MB) can be bypassed by offloading heavy compute to external APIs.

## 10.8 Deploy Everything — Phase B DONE ✅

Deployed the final pieces of the portfolio: the FelChat backend and the Android APK.
Completed the "Deploy Everything" capstone.

### Core concepts
- **Deployment:** Taking code from a local machine and making it available to the public internet.
- **GitHub Releases:** A feature for distributing compiled binaries (like APKs, .exe, .zip) without cluttering the source code.
- **Memory Limits:** Free tiers (like Render's 512MB) can crash on AI models. Solution: offload heavy compute (embeddings) to an external API.
- **APK Wrapping:** Wrapping a web app into an Android APK allows users to install it like a native app.
- **Live URL:** The final proof that a project works.

### The drill (what I actually did)
- Deployed FelChat to Render using the Hugging Face API for embeddings.
- Built the FelChat Android APK.
- Created a GitHub Release (v1.0) for the APK.
- Added the live URL and download link to the portfolio.

### Things I saw
- The APK is just a wrapper around the live web app.
- GitHub Releases are better than putting binaries in the repo.
- Offloading compute to an API saved the deployment.

### My own words (locked in)
- Repos are for source code, releases are for compiled binaries.
- If it's not live, it's not real.
- Use APIs to bypass memory limits.
- Deploy everything.

### Connection to other topics
- 7.4 (Hosting) — the platforms used.
- 7.8 (CI/CD) — deployment pipelines.
- 10.1 (Portfolio) — the first deployment.
- 10.2 (Blog) — the fullstack deployment.
- 11.4 (SRE) — uptime and monitoring.
