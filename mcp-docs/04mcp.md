# MCP Lifecycle - Complete Guide

## Introduction to MCP Lifecycle

The MCP lifecycle describes the complete sequence of steps that govern how a host and server establish, use, and end a connection during a session. It provides the rulebook for how the MCP architecture we learned in the previous video actually works in practice, step by step.

## Understanding Sessions

A session is basically one continuous connection between the client and the server. 

**Example**: If your host is Claude Desktop and you have a GitHub server connected to it, when you start Claude Desktop, it automatically connects to the GitHub server behind the scenes. This continuous connection remains active until you close Claude Desktop - this entire duration is called a session.

The MCP lifecycle is the sequence of steps followed during this entire session to establish, use, and end the connection.

## Three Stages of MCP Lifecycle

### Stage 1: Initialization Phase
The stage where your host/client attempts to connect with your server at the start of a session.

### Stage 2: Operation Phase
The stage where you send user questions to the server and the server responds back.

### Stage 3: Shutdown Phase
The phase where you break the continuous connection/session, either by closing the host (like Claude Desktop) or when the server shuts down (though this is less common and often not in your control).

## Stage 1: Initialization Phase - Detailed Breakdown

The initialization phase is **the first interaction** between client and server. According to MCP documentation: "The initialization phase MUST be the first interaction between the client and the server."

### Two Key Activities During Initialization

**1. Protocol Version Compatibility Check**
- MCP is a protocol that is continuously evolving with different versions
- Client and server verify they're on the same protocol version
- If versions don't match, future method calls might break the code
- This is the first thing checked during initialization

**2. Capability Exchange and Negotiation**
- Client tells the server what it can do
- Server tells the client what it can do
- This is essentially a handshake where they agree on terms for future communication

### Three Steps of Initialization Phase

**Step 1: Client Sends Initialize Request**

The client sends an initialize request to the server that looks like this:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "initialize",
  "params": {
    "protocolVersion": "2024-11-05",
    "capabilities": {
      "roots": {},
      "sampling": {}
    },
    "clientInfo": {
      "name": "ExampleClient",
      "version": "1.0.0"
    }
  }
}
```

Three important pieces of information are sent:
- **Protocol Version**: The date-formatted version the client is using
- **Capabilities**: What the client can do for the server (like roots for directory access, sampling for AI help)
- **Implementation Info**: Client name and version

**Step 2: Server Responds**

The server responds with the same three pieces of information:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "protocolVersion": "2024-10-07",
    "capabilities": {
      "tools": {},
      "resources": {}
    },
    "serverInfo": {
      "name": "filesystem-server",
      "version": "1.0.0"
    }
  }
}
```

The server shares:
- Its protocol version (so both parties know which MCP version they're operating on)
- Its capabilities (tools it offers, resources available)
- Its implementation info (name and version)

**Step 3: Client Sends Initialized Notification**

Once the initialization is successful (request sent and response received), the client sends a notification back to the server confirming the connection is successful:

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/initialized"
}
```

Notice there's no ID - this is a notification, meaning the server doesn't need to respond. Once this notification is sent, the client and server are now connected for the entire session, and the client can request any work from the server.

### Two Critical Rules for Initialization

**Rule 1**: The client should NOT send requests other than pings before the server has responded to the initialize request. During Step 1, the client can only send the initialize request (and optional ping requests) - no tool calls or tool list requests are allowed.

**Rule 2**: The server should NOT send requests other than pings and logging before receiving the initialized notification. Until Step 3 is complete, the server cannot send any other communication (except pings and logging statements).

The summary is simple: until these three steps complete, neither party is allowed to exchange any other type of messages. Otherwise, the system could crash because the proper handshake hasn't been established yet.

## Practical Demonstration - Initialization Phase

The setup includes:
- Claude Desktop installed on the machine
- File System MCP server installed on Claude Desktop
- File System server allows interaction with files at any location on the machine
- This is a local server running on the same machine
- Communication happens through STDIO

A terminal command is used to display the logging happening behind the scenes in Claude Desktop, showing the JSON-RPC messages being exchanged. The command filters and beautifies the log messages for better readability.

When Claude Desktop starts, it immediately connects to the File System server, and the entire handshake (initialization phase) happens, showing all the JSON-RPC messages discussed.

**Observed Flow**:
1. Client hits the initialize method on the server
2. Shows its protocol version
3. Shares no capabilities in this case
4. Shares implementation info (Claude AI, its version)
5. Uses JSON-RPC 2.0 with ID zero

Server responds:
- With its protocol version (different from client - slight protocol mismatch)
- Capabilities: has tools capability, no prompts, no resources
- Implementation info: Secure File System Server, version 0.20
- JSON-RPC 2.0 with same request ID

Client then sends:
- Initialized notification without an ID

All three steps are clearly visible in the terminal output.

## Version Negotiation

When there's a mismatch between the protocol versions shared by client and server:

**Example**:
- Client shares protocol version: "2024-11-05"
- Server shares protocol version: "2024-10-07"

The client checks its configuration file to see which MCP versions it supports. If the server's version is in the supported list, the client sends the initialized notification. If not, the client disconnects at this point, and no further communication happens between client and server.

In our case, the version sent by the server was supported by the client, which is why the connection was established and communication could proceed.

## Capability Negotiation

Client and server capabilities establish which protocol features will be available during the session. This is crucial for future communication - the client knows what it can demand from the server, and the server knows what it can demand from the client. Expectations are set.

### Client Capabilities

**1. Roots**
- Client provides access to its base directory to the server
- Example: If working with Cursor IDE (an AI host), Cursor provides access to its project folder to the File System server
- Allows the server to create new files or make manipulations in that directory when requested

**2. Sampling**
- MCP is a bidirectional protocol - not just client requesting from server
- Sometimes the server needs to request from the client
- The server can ask for AI help from the client
- Since the client has its own AI, it can perform tasks for the server
- Example: If asked to summarize all documents on the server (thousands of them), rather than implementing its own AI, the server asks the client to generate the summary using the client's AI

**3. Elicitation**
- Server can demand incomplete information from the client
- Example: Client tells GitHub server to fetch all repositories, but doesn't provide the API key
- Server recognizes incomplete information and requests: "I also need the API key"
- The server is making a request to the client for providing incomplete information

### Server Capabilities

**1. Tools**
- Functions that allow you to get work done from the server
- The most common capability used

**2. Resources**
- Allows fetching static documents

**3. Prompts**
- Helps understand how to get work done from the server

**4. Logging**
- Server can send logging statements to the client
- For long-running tasks (like train booking with multiple stages: form filling, payment, confirmation)
- Server periodically informs the client: "Form filled" (log sent), "Payment done" (log sent), "Confirmation received" (log sent)
- Same logging concept as in Python - server can log statements and send them to the client

### Sub-Capabilities

**1. listChanged**
- Server notifies client when new tools/resources are added
- Example: Server initially had five tools, then a sixth tool is added - server sends notification about the new tool
- Same for resources - notification sent when a new resource is added or removed

**2. Subscribe**
- Sends notifications for changes in specific resources
- Example: Connected to GitHub server, subscribed to README file of a specific repo - when changes occur in that README, a notification is sent to the client

These features are practical concepts that will be better understood when building custom servers and clients in future videos.

Capability negotiation during initialization sets expectations and enables proper communication between client and server going forward.

## Stage 2: Operation Phase

During the operation phase, the client and server exchange messages according to the negotiated capabilities. Two key principles must be followed:

1. **Respect the negotiated protocol version** - frame JSON-RPC messages according to the agreed protocol version guidelines
2. **Only use successfully negotiated capabilities** - only discuss capabilities that were confirmed during initialization

The operation phase can be divided into two parts:

### Part 1: Capability Discovery

The client discovers exactly which tools, resources, and prompts the server is offering. So far, the server has only indicated it supports tools, resources, and prompts - but the exact details haven't been shared yet.

**How it works**:
- Client sends JSON-RPC request hitting specific methods:
  - `tools/list` - to discover available tools
  - `resources/list` - to discover available resources  
  - `prompts/list` - to discover available prompts

**Server responds with detailed lists**, for example:
```json
{
  "tools": [
    "list_repos",
    "get_file", 
    "search_code",
    "create_issue",
    "list_PRs"
  ]
}
```

**Important**: This capability discovery happens automatically right after the initialization phase ends. The client automatically creates and sends these requests.

**Observed in Practice**:
After the three initialization steps, three batch requests were immediately sent:
1. `tools/list` (ID: 1)
2. `prompts/list` (ID: 2)
3. `resources/list` (ID: 3)

Server responded:
- For tools: Complete details of all available tools (read_file with description, input expectations, schema, additional properties; read_multiple_files; write_file; edit_file; create_directory; list_directory; directory_tree, etc.)
- For prompts: "Method not found" error (since server doesn't have prompts capability)
- For resources: "Method not found" error (since server doesn't have resources capability)

The complete list of tools received is stored by the host, which will later map user requests to the appropriate tool.

### Part 2: Tool Calling

Once capabilities are discovered, the actual work begins. When a user asks a question, the request is mapped to the appropriate tool and executed.

**Example Request**: "Can you tell me what's written in the hello.py file on my desktop?"

The flow:
1. Client forms a request hitting the `tools/call` endpoint
2. Specifies which tool is needed
3. Provides required arguments
4. Server serves the request and returns the file content

**Practical Demonstration**:

Query asked: "Can you tell me what's written in the hello.py file which is located on my desktop?"

**Observed Flow**:
1. Permission requested (allowed once)
2. Client hit `tools/call` endpoint to access list_allowed_directories
3. Server responded: only desktop is accessible
4. Based on this information, client called read_file function for desktop/hello.py
5. Server responded with the file's code content
6. Claude displayed the code

This is how the operation phase carries out - first discovering capabilities, then calling specific tools or resources based on requirements with the server responding accordingly.

## Stage 3: Shutdown Phase

The shutdown phase is when the session running between client and server terminates. There are two main reasons for termination:

1. **Client shutdown** (most common) - the client/host closes
2. **Server shutdown** (less common) - the server shuts down

Generally, one side initiates the shutdown, and typically it's the client. Servers generally don't shutdown the session.

### Key Difference from Other Phases

In the shutdown phase, **no JSON-RPC messages are exchanged** between client and server. In both initialization and operation phases, the heavy lifting of communication happened through JSON-RPC messages. But in shutdown, you won't see any JSON-RPC messages.

The entire responsibility for shutdown belongs to the **transport layer** (not the application layer). Two types of servers exist:
- **Local servers** - run on your machine, use STDIO transport
- **Remote servers** - run on another machine remotely, use HTTP transport

### Shutdown with STDIO (Local Servers)

**Case 1: Client-Initiated Shutdown** (most common)

When the client wants to shutdown:
1. Client closes the server's input stream (STDIN)
2. Client waits for the server to exit
3. If server doesn't exit, client sends a low-level signal to the OS called **SIGTERM** (Signal Terminate) - politely asking the server to pack up and leave
4. Client waits a bit more
5. If server still doesn't close, client sends **SIGKILL** (Signal Kill) - forcefully commanding the server to shut down immediately

The difference: SIGTERM is like politely asking the server to collect its things and leave; SIGKILL is angrily demanding it leave immediately.

**Case 2: Server-Initiated Shutdown** (rare - should be "may" not "should")

When the server wants to shutdown:
- Server closes its output stream for the client
- Server exits on its own

This second case is rare and doesn't require much focus. Generally, clients control the shutdown, not servers.

### Shutdown with HTTP (Remote Servers)

**Case 1: Client-Initiated Shutdown** (common)

The client simply closes the HTTP connection it had established with the server.

**Case 2: Server-Initiated Shutdown**

If the server running remotely wants to shutdown:
- Server closes the HTTP connection from its side
- Client should be prepared to handle such a dropped connection
- This indicates something went wrong on the server (overloading or other issues)
- Client should have the capability to:
  - Properly handle the shutdown
  - Gracefully close any running tasks
  - Attempt to reconnect with the server

The concept is simple: if the client initiates shutdown (the common case), it simply terminates the POST connection established through HTTP. That's the only thing that happens in the HTTP version of the transport layer.

### Practical Demonstration - Shutdown Phase

**Setup**: Claude Desktop open with File System server connected

**Action**: Simply closing Claude Desktop

When Claude Desktop closes, shutdown is automatically triggered and visible in the logs.

**Observed**:
- An event occurred: "server transport closed"
- No metadata present
- **No JSON-RPC messages were seen** during the shutdown process (confirming what was explained)

This completes the three stages/phases of MCP lifecycle: Initialization, Operation, and Shutdown. Everything shown in the terminal window represents the complete MCP lifecycle.

## Special Case Scenarios in MCP Lifecycle

While the regular flow (initialization → operation → shutdown) is what you'll generally see, some special cases can occur throughout the MCP lifecycle.

### Special Case 1: Pings

**Definition**: A ping is a lightweight request-response method defined in MCP.

**Purpose**: To check whether the other side (host and server) is still alive and the connection is responsive.

Sometimes during long-running tasks, client and server maintain a connection but haven't exchanged messages for a while. In such cases, one side periodically sends pings to the other.

**Ping Request Structure**:
```json
{
  "jsonrpc": "2.0",
  "id": 123,
  "method": "ping"
}
```

**Ping Response Structure**:
```json
{
  "jsonrpc": "2.0",
  "id": 123,
  "result": {}
}
```

The result is empty because this is just a ping request. Both client and server can send pings to each other - it's bidirectional.

**When Pings Are Useful**:

1. **Before Full Initialization** - During the initialization phase when establishing connection, checking if the other side is up. Both server and client can (and do) send pings.

2. **During Long-Running Tasks** - If a server is performing a long-running task and no communication has happened between client and server for a while, the client can send periodic pings. This prevents the connection from being silently dropped by the OS, proxy, or firewall (who might think the connection is no longer required). Pings signal that active communication is ongoing and the line should stay open.

### Special Case 2: Error Handling

Error handling in MCP is how the host and server signal that something went wrong with a request. It's not always the case that a client sends a request correctly and receives the right response from the server - sometimes things go wrong.

MCP's error handling follows JSON-RPC's standard error handling approach. MCP has inherited the complete standard error object from JSON-RPC. The error codes you'll find in JSON-RPC in any distributed system will be the same as in MCP.

**Where Errors Can Occur**:

1. **Initialization Phase** - Protocol version mismatch between the two parties
2. **Method Not Found** - Calling a method the server never announced or negotiated
3. **Invalid Arguments** - Calling a tool with invalid arguments (e.g., tool expects filepath but receives path)
4. **Internal Server Failure** - Server down or some internal issue while processing request
5. **Timeout Exceeded** - Client sends request to server, but client has pre-decided how long it will wait for response. If more time passes, timeout occurs
6. **Syntactical Issues** - The JSON-RPC message sent (from client or server) has syntax problems or isn't properly formed

These are some of the most common scenarios, though other scenarios can exist.

**Standard Error Object Structure in MCP**:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "error": {
    "code": -32601,
    "message": "Method not found",
    "data": {
      // Optional debugging information
    }
  }
}
```

Three elements in the error dictionary:
- **Code** - indicates what type of error occurred
- **Message** - tells the other party what went wrong
- **Data** - optional information to help with debugging

**Common Error Codes** (like HTTP's 404 Not Found, 500 Server Failure):

- **-32601**: Method not found (exactly what we saw in the file system connection)
- **-32602**: Invalid parameters (e.g., tool needs file but you sent path)
- **-32600**: Invalid request (the method you're hitting doesn't exist)
- **-32700**: Invalid JSON (request body is not valid JSON)
- **32000+**: Authentication failure, rate limit exceeded, quota errors, internal issues, etc.

You don't need to memorize these codes extensively, but having a rough idea about common error codes is helpful. Reading the descriptions makes the rest self-explanatory.

### Special Case 3: Timeouts

**The Concept**: Your client sends a request to the server, but the server is taking too long to respond. The problem is your user keeps waiting, which isn't good.

You can define a threshold - a timeout - after which you won't wait anymore and will cancel the request. This is what timeout means.

**Definition**: Timeout is about ensuring requests don't hang forever.

**Purpose**:

1. **Avoid Unresponsive/Overloaded Servers** - If connected to a remote server handling many clients, and it's taking too long to handle your request, you won't wait forever - you'll cancel your request and inform the user

2. **Free Up Resources** - Memory and CPU utilization for continuing the request won't be held infinitely - you'll free them up once you know the response won't come

3. **Provide User Feedback** - Most importantly, you can give feedback to the user that something went wrong, instead of having them wait for hours wondering if a response will ever come

**How Timeouts Work Step-by-Step**:

1. When building a client and writing client code, you use an MCP SDK
2. The MCP SDK provides a feature to set a timeout per request basis (e.g., 30 seconds timeout for a particular request)
3. You send a request from client to server
4. If the server takes more than 30 seconds to respond, the client triggers a timeout
5. Behind the scenes, the client sends a **cancellation notification** to the server saying "stop processing my previous request, I don't want the answer"
6. The server stops processing the request and doesn't send any answer back

**Cancellation Notification Structure**:

Example: Client had sent request to scan entire codebase and find which files contain the term "MCP". This is taking too long because the codebase is huge. Timeout duration/threshold is crossed.

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/cancelled",
  "params": {
    "requestId": 7,
    "reason": "Timeout exceeded after 30 seconds"
  }
}
```

Request ID 7 is used because the original request sent by the client earlier had ID 7. The reason is also provided: timeout exceeded after 30 seconds.

This is how timeouts work in MCP.

### Special Case 4: Progress Notifications

Sometimes your client gives a long-running task to your server, and it would be good if the server periodically tells the client how much progress has been made.

**Example**: Connected to GitHub server and asked it to scan all files in a repository to identify security vulnerabilities. This is a long-running task - checking all files in your codebase.

It would be helpful to be informed: "So far I've tracked 200 out of 400 files", "250 out of 400 files", "300 out of 400 files". This way the user knows how much time it will finally take and how much work is complete.

This is the benefit of progress notifications.

**Definition**: The purpose of progress notifications is to let the client know that a long-running request is still making progress.

**How It Works**:

1. When the client requests the server to scan all repo files, a **progress token** is added to the request metadata
2. The server then keeps sending **progress notifications** on that progress token

**Example Flow**:

Client request:
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "search_code",
    "arguments": {
      "repo": "example-repo"
    }
  },
  "_meta": {
    "progressToken": 7
  }
}
```

Notice the progress token in metadata (token name can be anything - here it's token 7).

Now the server understands it needs to constantly provide updates on how much work is done.

Server sends notifications:
```json
{
  "jsonrpc": "2.0",
  "method": "notifications/progress",
  "params": {
    "progressToken": 7,
    "progress": 60,
    "total": 100,
    "message": "Searching 600 out of 1000 files"
  }
}
```

The server has completed 60% out of 100%, and this notification reaches the client. The client displays this notification nicely for the user, providing real-time feedback on task progress.

**Real-World Example**: If you've used research assistant in ChatGPT or any other chatbot (though not sure if MCP is used behind the scenes), when you submit a query, you see a progress bar showing how much research is done and how much remains. This gives you as a user an idea of how much longer to wait.

This is just for better user experience. The work is happening behind the scenes anyway, but because of progress notifications, you're getting much better feedback as a user.

## Conclusion

This covers all the special cases and the complete MCP lifecycle. The entire terminal window output shown represents the full MCP lifecycle: initialization, operation, and shutdown.

So far, we've covered quite a bit - the WHY of MCP, the architecture, and the MCP lifecycle. This was the regular flow you'll generally see. Now we're ready to actually code something in MCP.

From the next video onwards, we'll jump into practical implementations. We'll build our own MCP servers and our own MCP clients. That's the part we're going to explore now.