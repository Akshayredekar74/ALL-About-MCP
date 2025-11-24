# MCP Architecture

Today's we focuses on the WHAT aspect of MCP. Originally planned to cover three topics in one video - MCP Architecture, MCP Lifecycle, and Advanced Concepts - but due to length, it has been divided into three parts. This first part covers MCP Architecture in detail.

The notes will explain the complete MCP architecture from first principles, starting with the most basic version and gradually adding details until reaching the final architecture diagram shown on screen.

---

## The Simplest Version of MCP Architecture

At its most basic level, MCP architecture consists of only two components: a Host and a Server. Note that in the previous video, the term "client" was used instead of "host," but for this video, we'll start fresh from scratch.

![Alt text](./images/image.png)


### Understanding the Host

The Host is basically our AI chatbot that users interact with. When a user has a question, they ask it to the Host through a prompt. Behind the scenes, the Host is connected to an LLM - this could be OpenAI's LLM, Anthropic's LLM, or Gemini's LLM. What we see on the left side of the screen is essentially an AI chatbot setup. This can be a pre-built AI chatbot like Claude Desktop or Cursor IDE, or it can be a custom-made chatbot that you've built yourself, like we built in the LangGraph playlist. But the setup remains the same.

### Understanding the Server

The Server is basically a tool that has the capability to execute a particular task. This server could be GitHub's, which helps you manage a Git repository very easily. Or it could be Slack's, which helps you read or write messages in Slack channels. Or it could be Google Drive's, which helps you manipulate files in your Drive account. The basic concept is that there are two entities - one is Host and the second is Server - and all communication is happening between these two entities.

### Example Communication Flow

Let's understand through an example. Suppose a user asks: "Are there any new commits on the Git repo?" What happens is that first, the user sends this question as a prompt to the Host. Now the Host has a very simple job - it takes this prompt and sends it as-is to the AI (the LLM). The LLM reads this question and realizes that its answer is not in its training data, which means it needs some external tool or server to answer this question. Then it checks what servers are available to it and realizes that yes, it has a GitHub server. So it immediately tells the Host: "I don't know the answer to this question, but in order to find the answer, go and ask the GitHub server."

Now what does the Host do? It quickly goes and talks to the GitHub server and gives it the query. The GitHub server checks behind the scenes whether any new commits have come to the Git repo. And whatever new commits have come, it hands back the list to the Host. Now the Host takes this information back to the LLM. Now the LLM has sufficient information to answer. So now the LLM tells its answer back to the Host, and the Host shows that same answer to the user through the UI.

This is the overall simplified version of MCP's architecture.

---

## Introducing the MCP Client

Now we've understood the simplest version of MCP architecture. Let's add a bit more refinement to this simple version. The summary so far has been that in MCP architecture, there are two main parties - one is Host, the other is Server, and all communication is happening between these two parties.

But this is not completely true. In reality, your Host never talks directly to the Server. Whenever the Host needs to talk to the Server, the Host goes to a helper friend, and in our case, that helper is the MCP Client.

### What the Client Does

The Client is basically that entity which helps the Host communicate with the Server. No direct communication between Host and Server is possible. Each communication will be via the Client.

If we zoom in a bit on the Client, its biggest quality is that the Client can speak the same MCP language that the Server speaks. And that is why it's super easy for the Client to communicate with the Server.

### Revised Communication Flow with Client

Let's see through the same example how the entire communication changes with the Client's arrival. Again, our user asks the chatbot (the Host): "Tell me, have there been any recent commits in my Git repository or not?"

Now what does the Host do? It takes this prompt and generates a high-level request from it: "Find the recent commits in the Git repository," and it gives this high-level request to the Client. Now what is the Client's job? It converts this high-level request into an MCP-compatible request. And once it's converted, the Client sends that request to the Server.

Since that request is in MCP format, the Server can easily read it, understand it, and after that, the Server starts its work. After finishing its work, it generates a structured MCP response and that response comes to the Client. And now another job of the Client is to translate this structured MCP response into a language that the Host can understand and work with.

This is the process after the Client's arrival.

---

## Client-Server Relationship

Let's talk a bit more about this client-server relationship and communication. In MCP, the relationship between Client and Server is a one-on-one relationship. The simple meaning is that your Client can connect and talk to only one Server at a time.

If you've connected another server to your Host in your system - suppose the first server was GitHub's and the second is Slack's - then now this Client that is currently connected to the GitHub server cannot directly communicate with this second server, because the relationship is one-on-one.

So now if the Host wants to talk to this new server, it will need another Client. And this new Client will again connect in a one-on-one manner with the Slack server. Similarly, if your Host connects to one more server, then again we'll need a third Client for this server to talk to, and this third Client will talk to this third server in a one-on-one manner.

### Phone and SIM Card Analogy

In a nutshell, what you see now is MCP's architecture. If you want to understand this entire thing in a better way, let me give you an analogy. Suppose you need to talk to someone, make a call - what do you use to make the call? Obviously a phone. And what does a phone need to make a call? A network - Airtel's network or Jio's network, right?

But your phone doesn't directly communicate with the network. For this work, there's a device, a helper device that we call a SIM. Right? So in this case, the phone is the Host. The SIM is the MCP Client. And this network - whether Airtel's or Jio's - is your Server.

I hope you're understanding this analogy. And in this phone case too, if you have such a requirement that you need to connect to more than one network - meaning you need Airtel's network, you need Jio's network, you need Vodafone's network - what will you do? You'll install multiple SIMs on your phone - one for Airtel, one for Jio, one for Vodafone. And again, the SIM will have a one-on-one relationship with the network.

So exactly this same thing is seen in MCP architecture.

---

## Architecture Summary and Benefits

If I summarize for you, the basic concept is that in MCP, one Host (an AI chatbot) can connect to multiple servers - one GitHub server, one Slack, one Drive. But the Host doesn't do low-level communication directly with these servers. To achieve this low-level communication, what does the Host do? It installs one Client per server basis, and then each Client's responsibility is to handle end-to-end whatever communication happens with their respective server.

This is the architecture that MCP follows.

### Why This Architecture? Two Major Benefits

**First Benefit: Decoupling**

The architecture is decoupled, meaning there is a separation of concerns. Think about it yourself - what the Host is talking about with GitHub and what the Host is talking about with Drive or Slack - these two communication channels don't know anything about each other. There is a separation of concern. Communication with GitHub happens in its own way, with Drive in its own way, with Slack in its own way.

Because of this decoupling, a sense of safety comes into the system. Tomorrow, if there's a problem in the GitHub communication line, the Slack communication line will still work properly, or the Drive communication line will work properly. So a sense of safety is developing.

**Second Benefit: Scalability**

You can do things in parallel. Think about it - if a request comes from the user's side where I need to do some work with Slack and also some work with GitHub, since I have two separate clients to talk to these servers, I can have both these tasks done in parallel, which makes my overall task execution faster.

So the first benefit is decoupling and the second benefit is scalability. Scalability means that with the help of this architecture, you can connect as many servers as you want with one Host. What do you basically have to do? You have to keep adding one client per server basis inside the Host. As many servers you have, that many clients inside the Host, and your setup can scale as large as you want.

These are two major advantages of this architecture.

---

## Understanding Primitives

I hope by now, based on our discussion, you have a clear idea about Host, Client, and Server. Now let's add a bit more detail to our discussion. Let's refine this architecture a bit more. Next, we'll learn about Primitives, which is also a very important concept in MCP architecture.

### What are Primitives?

If I give you a very simple definition, Primitives are things the Server can offer to the Host. Basically, whatever offerings the Server provides to the Host in this entire architecture, we call those Primitives.

The Server provides us three types of things in total:

**1. Tools** - With the help of which you can get any work done by the Server

**2. Resources** - Some documents or static knowledge

**3. Prompts** - Predefined templates and instructions

Let's discuss all three quickly.

### Tools Primitive

Tools are basically actions the AI can ask the Server to perform. Suppose you've connected your AI chatbot or Host to the GitHub server, then whatever things the GitHub server can do for us, we'll call those Tools.

For example, if my GitHub server can quickly tell me how many commits are in my GitHub repository - that is one Tool. If my GitHub server can tell me how many issues are currently active in my Git repo - that's also a kind of Tool, a kind of functionality. My GitHub server can also tell me the number of Git repositories in my Git profile. So these types of things that my GitHub server is doing, we call these Tools.

Similarly, if your AI Host is connected to a Google Drive server, what kind of Tools or functionality can Google Drive give you? Google Drive will give us functionality to search for a particular file or folder on your Drive account. Or it can give you functionality with the help of which you can create new files on your Google account.

I really hope you've understood the first Primitive, which is Tools.

### Resources Primitive

Resources are basically structured data sources that the AI can read. Basically, your server has some documents that your Host (AI chatbot) can fetch.

If we take the example of GitHub server, what can you do in the GitHub server? You can fetch and bring the README file of any GitHub repository. So this README file that's sitting there is a type of static resource.

Similarly, suppose you've connected your AI chatbot or Host to a database server, then there you can fetch a database's schema as a resource.

### Simple Differentiation: Tools vs Resources

The simple differentiation is that if what you want to bring is static in nature - meaning it's not changing - then it will come under Resources. And if something is dynamic, like how many commits are in the GitHub repo (which keeps changing), how many issues are in the GitHub repo (which keeps changing), how many GitHub repositories are in your account (which keeps changing) - to fetch these types of things, you have Tools.

I hope you've understood both these things so far.

### Prompts Primitive

Now let's talk about the third Primitive, which is a bit confusing. The third Primitive is Prompts. About Prompts, it's written here that Prompts are predefined Prompt templates and instructions that the Server offers to help shape the AI's behavior.

Let's understand this through an example. Suppose you have this setup - you have an AI chatbot or Host that is connected to a single server, and that server is GitHub's server. And since this is a server, it has three things to offer - it has Tools, it has Resources, and it has Prompts.

Now our user came and told our chatbot: "Create an issue for a bug. The login button doesn't work." So our user wants to create an issue in our Git repository, and the issue is that the login button on the website isn't working.

### Example Without Prompts

Now what will happen? What will the entire flow be like? Our Host will tell our Client - let me turn on this laser pointer. So what will our Host do? It will tell our Client: "You go to this server and find out which Tool can help us create an issue."

It was found that there's a Tool called "create issue." So now what will happen? Behind the scenes, our AI Host will generate a text in which it will be written: Title is "Login Bug" and Body is "The login button doesn't work." And our Host will give this text to the Client and say: "Go tell the server to call the create issue function and create this issue on the Git repo."

This whole flow is fine. The only problem is that this text you've generated from your LLM or AI Host is a bit vague. Generally, when you create issues on Git repos, they should be more descriptive, right? But since we didn't give our LLM (AI Host) any guidelines about what format should be used when creating issues, it created the issue in a vague way on its own, which is not a very good way of doing it.

### Example With Prompts

This problem is solved by the Prompt Primitive. In the Prompt Primitive, what happens is that you create and keep a prompt like this on the server. First, you give your Prompt Primitive a name - the name is "Issue Report Prompt." You give it a description so that your LLM can read and understand when it can use this particular prompt. Here it's written: "Write clear detailed GitHub issues." And here it's written: Role - System, and Content - "Always include: Title, Steps to Reproduce, Expected, Actual, Environment." All these things should be there when you're creating an issue.

So since this instruction has now been given to my LLM, now the text it generates will look something like this. First, it will clearly write: Title is "Bug in Login Button." Steps to Reproduce - what are they? Open login page, enter credentials, press login button. Expected Behavior was that login should happen, but Actual Behavior - what happened? Nothing is happening. And Environment - what is it where we tested this? Chrome, Mac OS.

So now what will happen is that this particular text will go to the server through the Client, and this is a better way. So what changed in this? We created a guideline sort of on the server. Now my AI Host's LLM is reading that guideline and learning to use the server in a better way.

So basically, the concept of the Prompt Primitive is that with its help, an AI Host learns to use the server in a better way. And this doesn't work in every case - there are some specialized cases where you'll find this helpful. But again, this option is available to you in MCP.

In a nutshell, Primitives are basically offerings that a Server gives to the Host, and there are three main offerings: Tools (basically to perform some action), Resources (to give some static document), and Prompts (to guide the AI, to guide the AI's response).

I hope you've understood up to here.

---

## Standard Operations for Primitives

Now MCP doesn't just give you Primitives - it also gives you some standard operations or functions to deal with those Primitives. I've made a list here, let me tell you quickly.

### Operations for Tools

For dealing with the Tools Primitive, you get two functions:

**tools/list** - With the help of this, your Client inside the Host directly asks the server: "Tell me, brother, what tools can you provide?" So if I call this function from the Client's side, this function will go to the server, and it will bring out a list of whatever tools are inside the server, whatever functionalities there are.

So if my GitHub is the server, the list will look something like this: There is a function to create an issue, there is a function to push the code, there is a function to commit the code, there is a function to read the number of repositories. Whatever functions are available, you'll start seeing a list of all those functions.

**tools/call** - Similarly, there's another function for dealing with Tools. With the help of this function, you can call whichever functionality you want to use. So suppose if I want to create a new issue, what will I do? I'll simply call "create issue" and whatever arguments I pass, that function will execute based on those arguments. It's written here: "Client tells the Server - Please run this particular Tool with these particular arguments."

So there are two standard operations for working with Tools.

### Operations for Resources

For working with Resources, you actually have four standard operations:

**resources/list** - This will tell you how many static documents are available on your server that you can fetch and bring.

**resources/read** - With the help of this, you can read a particular document. See, it's written alongside: "What resources are available?" the Client is asking. In "read," "Give me the content of this resource," the Client is asking.

**resources/subscribe and resources/unsubscribe** - Basically, if changes are happening in the document, then the server will tell you. If you've subscribed and unsubscribed, then you won't be notified of changes to the Client.

### Operations for Prompts

And thirdly, for Prompts too, there are these same two functions:

**prompts/list** - Which tells you the set of all functions

**prompts/get** - Which brings you a specific Prompt template

I hope you're understanding. Again, this is a bit practical. When we code in the next video and build our own server, I'll show you how these functions are implemented.

I hope you've understood things up to here.

---

## Architecture Summary So Far

Let's do one thing - let's summarize what we've discussed so far before concluding this Data Layer discussion. Our entire discussion so far can be summarized in this one single image.

About MCP's architecture, we learned that there's one thing called Host, which is basically our AI chatbot, and what can we do with it? We can connect it with multiple servers - like Slack server, GitHub server, Google Drive server. Just one thing you need to keep in mind - to connect with every server, to communicate, you need a single Client. So if you're connecting with three servers, you'll need three separate clients.

And your every server offers you some Primitives. Those three Primitives are Tools, Resources, Prompts. And then MCP also offers you some standard methods or functions to talk to those Primitives - like /list, /call.

This is all we've learned so far. I really hope whatever discussion there has been so far is completely clear in your mind.

---

## Data Layer in MCP Architecture

Now let's take our discussion a bit further and add a bit more detailing to whatever MCP architecture we've learned so far. We now need to discuss two final things, and those two final things are MCP architecture's Data Layer and Transport Layer. Although both these concepts are a bit technical, trust me, if you understand both of these properly, then you'll have complete knowledge of MCP architecture.

Let's do one thing - let's start first with MCP's Data Layer.

### What is the Data Layer?

First, it would be right to define what the Data Layer is. I've written a small definition here: "The Data Layer is the language and grammar of the MCP ecosystem that everyone agrees upon to communicate."

It's a very simple definition, but to understand it better, let's go back once to this summary diagram. If you remember, up until now I've constantly said one thing - that in MCP, communication happens between two parties - Client and Server - and the conversation that's happening, the language it's happening in, that's what we're calling MCP.

But until now, we haven't had any detailed discussion about that language. What does that language look like? What is the grammar of that language? How is it written? What are the rules? We haven't discussed all this. And this is exactly what you have to discuss and understand when you study the Data Layer.

So that's what we'll do now. We'll understand this language in and out. We'll understand its grammar in and out. But before doing all this, I want to tell you one very important fact about MCP's Data Layer.

### JSON-RPC 2.0 as the Foundation

The fact is that in MCP, **JSON-RPC 2.0 serves as the foundation of the Data Layer**. Now I know this statement is a bit confusing, especially because a completely new term has come up - JSON-RPC. But what's written here in simple language is that the grammar of this MCP language is provided to us by JSON-RPC. JSON-RPC gives us the rules to write the language of MCP.

I know everything has become a bit tricky, but let's break it down step by step. You've understood the Data Layer. Now it's becoming clear that to understand the Data Layer, JSON-RPC is some important thing that needs to be understood.

So let's do one thing - let's take a pause, go back a bit, and once try to understand what JSON-RPC is.

---

## Understanding JSON-RPC

### Full Form and Components

First, what is its full form? The full form of JSON-RPC is **JavaScript Object Notation Remote Procedure Call**.

Now I'm pretty sure you've heard about JSON before. We've discussed it many times on this YouTube channel. But you might have heard about RPC for the first time. RPC is actually a very famous term, especially if you come from a distributed computing background - RPC is used a lot there. But no problem, if you haven't heard of it, I'll explain it to you in detail again.

### What is RPC (Remote Procedure Call)?

I've defined RPC simply in a paragraph here. Let's read it once, then understand it:

"A Remote Procedure Call allows a program to execute a function on another computer as if it were local, hiding the details of the network communication and data transfer. This abstraction makes it easy to build distributed applications."

In simple language, if you're building a distributed application - building a distributed application means an application where one component is on one machine and another component is on another machine - in this type of scenario, RPC helps you.

Consider a scenario where you're writing a program, but the functions that program needs, the dependencies it needs, the libraries it needs - all of those are on another machine. So obviously, when you execute that program, for its proper execution, you'll have to call those functions that are currently on another machine. RPC helps you do this.

In fact, RPC calls those functions in such a way that it seems like those functions are not on another machine but on your own machine. A simple example I can give you: instead of writing `add(2, 3)` the way you call functions, you simply send an RPC request saying: "Please run add with parameters 2 and 3." It becomes this simple to execute functions on another machine.

So this is what RPC is - it's basically calling a remote procedure or function. That's it.

### What is JSON-RPC?

Now even if you don't completely understand RPC yet, no problem. We'll get into its technicalities. For now, let's do one thing - let's come back to JSON-RPC. We've understood RPC, let's talk about JSON-RPC.

The name itself makes its work clear. JSON-RPC is basically a marriage between RPC and JSON. Read this definition here:

"JSON-RPC combines the concept of Remote Procedure Calls with the simplicity of JSON, allowing developers to structure RPC requests and responses in a standardized JSON format."

In simple language, you need to write Remote Procedure Calls. To call functions on another machine for a program on your machine, how will you do this? Using RPC. But the RPC requests you need to write, what are you writing them in? In JSON, which is a standard kind of language for this type of communication.

So the marriage or mixture of both of these is what we call JSON-RPC. And the version of JSON-RPC that's currently running is version 2, which is why this complete term is JSON-RPC 2.0.

### JSON-RPC Request Example

![Alt text](./images/image1.png)

Now even at this point, if things aren't making sense to you, let me now explain through a proper example what JSON-RPC looks like and how it works.

Suppose I need to make a request. I'm running a program on my machine, but that program needs a function to do its work, and that function is on another machine. So I need to make a Remote Procedure Call, but I'll do it with what? With JSON-RPC.

So my request will look something like this - see, what's on your screen now is a JSON-RPC request. My machine, the client machine, is requesting something from the server in this way.

Look at its components - you've basically made a dictionary-like structure. In it, you've written the first key as "jsonrpc" and its value as "2.0". In this line, you're specifying that for this particular request, I am using JSON-RPC, and its version is also 2.

In the second line, you're telling the name of that function which you want to execute, want to call on the server. That function's name is "add".

In the third line, you're telling with what parameters you want to call that function. So I want to give input of 2 and 3 to that function, and I want that function to execute on the server and send me the result for these two inputs.

And lastly, there is an ID. This is basically an ID that I have to match when the response comes back.

So this is how a JSON-RPC request looks like.

### JSON-RPC Response Example

Now I've sent this to the server. Now the server will respond from the other side. So the server's response will also be in JSON-RPC, and its response will look something like this.

It will also write here: jsonrpc version 2.0 - it's necessary that the version matches. After that, the next thing it will tell is what the result is. So it called the add function directly on the server, whatever result it got, it's sending in the result parameter, in the result key.

And last, ID 1 - basically to match the ID. So when this comes back to the client, the client will match that yes, I had sent ID 1, ID 1 is also coming back from there, meaning this is correct, I can accept it.

So this is how a request-response works in JSON-RPC. You can understand it somewhat like REST API. In REST API too, we do similar work - we communicate between two machines, right? But that's based on REST API principles. GET, POST - these types of verbs are used there. This is a slightly different variant of that, a different flavor.

### Error Response Example

Now in this, suppose we said method "add" here. Now suppose there's no method called "add" on the server. So in this case, what will happen? The response that will come from there will look something like this - I'm still talking in JSON-RPC language, but instead of showing me the result, it's sending me an error.

And what's the error message? "Method not found," and it has also given me a code. What's the code? -32601. So just like HTTP has error codes - 404, 500 - similarly, here in RPC, in JSON-RPC too, there are error codes. There are standardized error codes.

And here again the ID came, which my client will match to understand which response came for which request.

So this is what JSON-RPC is.

### Why MCP Uses JSON-RPC

Now the thing to understand is that in MCP, the communication happening between the Client and the Server - that communication is written in this type of way. This is the grammar of that language. These are the rules. These rules are followed for that communication.

I really hope you're understanding all this at least a bit so far.

---

## How MCP Uses JSON-RPC

Now let me show you how MCP's Data Layer uses JSON-RPC to generate requests and responses. I'll show you different scenarios, and I'll show you what the request looks like in different scenarios, what the response looks like.

### Scenario 1: Discovering Available Tools

First, suppose a scenario where we've connected our GitHub server to our AI chatbot for the first time. Our AI chatbot will want to know what Tools are available with the GitHub server.

I told you there's a standard operation to find this out, a standard function called **tools/list**. Now how is this function called in JSON-RPC? Look at this.

This is our Client's request. The Client will form exactly this structured message:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/list",
  "params": {}
}
```

jsonrpc 2.0, it will create an ID - for now, I've kept 1 in the ID. Method name is tools/list, just like "add" was there. And it won't send any parameters because this particular method doesn't need any parameters.

Now this request will go to the server. The server knows how to talk in JSON-RPC, so it will do its work and generate a response something like this:

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "tools": [
      {"name": "list_issues", ...},
      {"name": "list_pulls", ...}
    ]
  }
}
```

jsonrpc 2.0, ID same, matched. In the result, inside tools, inside a list, it will send the names of all its tools. It will say I have one Tool called "list issues" which can find and tell all the repository's issues, and a second Tool called "list pulls" which can tell all the PRs.

Now there will be more tools here too, right? For now, I've written two example tools. Plus, this JSON-RPC message won't look exactly like this - there will be a bit more technicality in it. I'm just showing you the simplified version, but roughly the skeleton will be like this.

So this is how Tools are discovered.

### Scenario 2: Calling a Specific Tool

Then suppose normal conversation is happening between Client and Server, and the Client wants to use a particular Tool on the server - it wants to use the "list issues" Tool. So I told you which standard function is there for this - **tools/call**.

Now the request body will look something like this:

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/call",
  "params": {
    "name": "list_issues",
    "arguments": {...}
  }
}
```

Again jsonrpc 2.0, the ID will be something else. Method name is "tools/call". This time I'll have to send parameters. I'll be told the parameters beforehand. When I see the list of tools here, in this particular response, I'll be told what parameters each function requires. So the Client will have this information, so based on that information, it will say in params: yes, the name is this and the arguments are these.

So this request will go to the server. The server will do its work and respond back. It said that currently there are two issues in that particular Git repo:

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "result": {
    "issues": [
      {"id": 1, "title": "...", "state": "open"},
      {"id": 2, "title": "...", "state": "open"}
    ]
  }
}
```

ID, title, state open. Here's the second one. So in this way, I can call a particular Tool.

### Scenario 3: Listing Resources

Similarly, you have another Primitive of Resources. So suppose I want to see what Resources are available on the server. The Client will write this JSON-RPC:

```json
{
  "jsonrpc": "2.0",
  "id": 3,
  "method": "resources/list",
  "params": {}
}
```

2.0, ID 3, in method "resources/list" - standard method. No parameters needed.

Then the response will come like this - that I have these two documents, you can use them.

### Scenario 4: Reading a Specific Resource

Now if I want to read a particular document, what will I do? As a Client, what will it do? It will form this JSON-RPC. Here it has called this method "resources/read" - I told you - and in the parameter, it will pass the URL.

Then in the response, things will look like this - here you'll get the URL and here whatever text is in that particular document will come to the Client.

### Scenario 5: Batching Multiple Requests

One more interesting thing - although we haven't discussed this yet - in JSON-RPC, what can you do? You can send multiple requests to the server at once. This is possible. This is called batching of requests.

So suppose I want to get two things done at once - I want to list issues and also see pull requests. So what I can do is I'll write these RPCs inside a list - one RPC call for listing issues and one for fetching pull requests.

And accordingly, you'll also get a response from the server. The server will give you the response for both merged together.

So batching is also possible in JSON-RPC.

### Notifications

After that, there's one more thing I haven't told you about yet, but I'll tell you ahead - here you can send notifications. What this means is that the Client can send a notification to the Server if it wants, or the Server can send a notification to the Client if it wants.

Now what's the difference between notification and normal request-response? Let me clarify that once.

The concept of request-response is what? If a request is generated from the Client's side and it reaches the Server, then the Server's responsibility is to generate a response back, right? Basically, for every request, there has to be a response. This is an important thing.

But in the case of notification, what happens is you're generating a notification. Suppose the Client generated a notification for the Server, then the Server has no responsibility to reply to it. Notification is like fire and forget. If the Server sent a notification, the Client will just see it - no need to reply.

So this is the difference between request and notification. A request needs a response. A notification doesn't need any response.

So here in JSON-RPC, if you want, you can send notifications. Like a little while ago I


told you that you have a subscribe and unsubscribe method in Resources. By subscribing, what will happen is that your Server, whenever there are changes in the document, will notify the Client that look, changes have happened in this document.

So to do this work, you'll have to use the concept of Notification. Look at this - this is an example notification that the Server is sending to the Client's side, and what's the notification? That this particular file has been updated. What's the name? Who updated it? When was it updated? I'm sending all this information to the Client, because it has subscribed.

Now what's an interesting thing to see here - in this particular entire JSON-RPC body, ID is not being used. ID is not being used because we don't need a response back. Whenever you need a response back, your request will have an ID, and the response will reply back on the same ID, as was happening until now.

Look at this - until now, whatever ID you were sending in the request, the same was coming in the response. In notification, there's no such need. So notification is also a very important concept, and it's also a very important concept of MCP. I'll tell you ahead - for now, just remember that because of JSON-RPC, the feature of sending notifications has come into MCP architecture.

### Error Example

And lastly, let me show you an error example. Although I told you a little while ago too. Suppose our Client called the "list issues" function, and the repository name it gave is not even available on our GitHub. So the error response that will come back will look something like this.

jsonrpc, ID is the same, and in error, an error code will come - as I said, different error codes exist in JSON-RPC. I'll tell you what error codes there are. And this is the message we're getting: "Missing required field: repo." Oh okay, the error here was that when the Client called this function, it only sent the owner's name, didn't send the repo name at all. So obviously, you'll get an error back from there saying, "Brother, which repository's issues should I tell? You didn't even tell me the repository name."

So this is kind of - I quickly told you how with the help of JSON-RPC, you structure requests and responses, how the Client does its work, how the Server does its work.

I really hope you've got a bit of an idea now. I know this is a very technical topic, and most likely you won't need to write code at such a low level either. There are libraries that do all this work internally. I just showed you this entire thing so you have a conceptual understanding.

---

## Why JSON-RPC Over REST API?

Now before concluding this Data Layer discussion, I want to answer one last question. And that question is: when Anthropic's team was designing MCP's architecture, why did they think that all the work of the Data Layer, we'll get it done with JSON-RPC?

I mean, this question is logical because think about it - what do we essentially want to do? We have two machines. One is our Host machine where our AI chatbot is running, and the second machine is our Server machine where GitHub's code is kept, right? And what do we want? We want to be able to call some functions of the GitHub machine from our Host machine, right? We're doing exactly this work.

We want to know how many issues are in our GitHub repo on our GitHub server - we need its count. So essentially what we are doing is we want to execute a function on a remote machine from our machine and bring its result to us.

Now one way to do this work could have been REST API too. Think about it. REST APIs do exactly this work. We've studied about them in FastAPI too. You could simply use GET API. So why did Anthropic's team think that JSON-RPC would be better than REST API?

This is an important discussion to have, because then you'll understand the mindset a bit - what is there in MCP that REST API can't do but JSON-RPC can do.

So I'll give you five reasons. Actually, there are more reasons than that, but I'll give you five main reasons.

### Reason 1: Lightweight Protocol

The first reason is that JSON-RPC is a lightweight protocol. What does lightweight mean? Let me compare it with REST API. In REST API too, what are you doing? Sitting on one machine, you're calling functions of another machine. But since REST API communicates through HTTP behind the scenes, in REST API, many headers get attached to your request, a lot of metadata gets attached.

So basically, creating that entire request is a bit of hard work. If some error comes in it, debugging it is hard work. Plus, sending it from one place to another - since there are more things in it - is a bit time-taking, costly.

In JSON-RPC, I showed you how simple a request looks. Look, this simple is our JSON-RPC request. Here you're not seeing any headers, not seeing any metadata. Very simply in JSON, you've simply written text, and you're using this to establish the communication.

Writing this is easy, debugging this is easy, and sending this over a transport medium is also easy - from one machine to another machine's side. This was a very big reason for selecting JSON-RPC.

### Reason 2: Bi-directional Communication

Second, JSON-RPC supports bi-directional communication. If you talk about REST API, there's also a client-server architecture there, but it's one-way communication. Always your client sends a request to the server's side, the server responds.

But in JSON-RPC, actually two-way communication can happen. Until now, what I've shown you is the Client forming requests and sending them to the Server. But the opposite is also possible. If you want, your Server can generate a request for the Client, and the Client will respond. This is also possible.

In fact, in some future videos, I'll teach you some advanced concepts where this thing will happen.

### Reason 3: Transport Agnostic

Third, JSON-RPC is transport agnostic. First, understand the concept of Transport - we'll also study Transport Layer ahead, where the same concept will be there.

The basic concept of Transport is that right now what are we doing? Sitting on one machine, we're calling functions of another machine, right? So this communication that's happening between these machines, through what is it happening? That's what we call Transport.

So in the case of REST API, this Transport is HTTP, right? But in JSON-RPC, there's no such fixed transport defined. In fact, JSON-RPC is flexible. It will work with HTTP, it will work with STDIO, it will work with WebSockets. In fact, if you want, you can even write your own custom transport, and JSON-RPC will support that too.

Now in the Transport Layer, I'll tell you the exact reason why being transport agnostic is beneficial. Trust me in a little while, this point will become completely clear to you - what benefit MCP gets from JSON-RPC being transport agnostic.

### Reason 4: Supports Batching

Fourth point: it supports batching. In REST API, you can send only one request at a time to the server. If you want to send a second request, you have to do the work again.

Here I showed you how you can do batching in JSON-RPC. And in the AI world, many times you'll come across scenarios where you need to send multiple requests to the server at once. So JSON-RPC helps in that because it has batching support.

### Reason 5: Supports Notifications

And the last point is: RPC supports notifications. Again, in REST API, you don't have the notification feature. You simply write a request and you'll get a response back. You can't send notifications there. There, a one request-one response model is followed.

But here if you want, you can fire notifications. Response won't come back. This feature is available to you.

And apart from this, there are five-six more reasons that I studied from the documentation of MCP. There are multiple reasons why Anthropic's team thought that instead of using some other protocol, we are going to use JSON-RPC.

So I know this entire Data Layer discussion became a bit technical, but I told you at the beginning - this is a bit technical. But I tried my level best to give you the most simplified explanation.

I really hope I was able to explain to you at least a bit what the Data Layer is, what are its nuances, how JSON-RPC plays its role in it.

---

## Transport Layer in MCP Architecture

So now we've studied quite a lot in MCP architecture. Just one last thing remains to be studied, and that is MCP architecture's Transport Layer. So first, I'll tell you what the Transport Layer is, and then we'll go into its details.

Here I've written a small definition. The definition says: "The Transport Layer is the mechanism that moves JSON-RPC messages between the Client and Server."

It's a simple definition, but still let me explain it to you. In all the discussion we've had so far, one thing is very clear - that in MCP, communication happens between two parties: Client and Server. And this conversation that's happening, they can communicate with each other because they talk in the same language, right?

And we understood the mechanics of that language, we understood its grammar. We learned that the language in which the Client is communicating with the Server and the Server is communicating with the Client is written in JSON-RPC. The request the Client is writing, the response the Server is giving - both are written in JSON-RPC.

But until now, we haven't discussed how these messages that the Client is writing or the Server is writing are reaching each other. What is the medium through which this entire message is traveling?

The answer to this question is the Transport Layer. The Transport Layer is that mechanism in MCP with the help of which your JSON-RPC messages reach from Client to Server and from Server to Client.

### Modes of Transport

Now in the Transport Layer, there's always a mode of transport. And that mode of transport depends on what type of server you're dealing with. Now you might think what does "what type of server" mean - isn't there only one type of server?

No, servers are actually of two types in MCP. Maybe you know. If you don't know, then listen carefully.

### Two Types of Servers

In MCP, you'll find two types of servers: **Remote Servers** and **Local Servers**.

Let me define both of them. Let's talk about Local Server first.

**Local Server** - A Local Server is a server that's running on the same computer on which the Host is running. Basically, a server that's installed on the Host's computer, we call that a Local Server.

**Remote Server** - A Remote Server is a server that's installed on another computer on a network or on the internet.

So these two types of servers you'll always see in MCP.

### Demo of Both Server Types

In fact, let me show you a demo of both types of servers. On my machine, I've installed Claude Desktop, and I've also installed many MCP servers. Let me show you a Local Server first.

I've installed a Local Server called **File System Server**. What's special about this server is that it's installed on my own laptop. And if I ask it which file is in any particular directory, this server will tell me.

Let me give you an example. Suppose I asked: "Is there a Python file on my desktop?" Now Claude will automatically understand that it should go to the File System server. Look, now the File System server has triggered, permission is being asked from me, and now it's going to my desktop and searching whether there's a Python file or not.

So for now, it's saying there's no Python file. I said: "List down all the folders that are present on my desktop." Again it took permission. Here are my folders that are currently on my desktop. In fact, there's a hello.py file too - it couldn't find it in the previous question somehow. But you get the idea - this is a Local Server, and obviously this server needs to be local because otherwise it wouldn't be able to tell what file is in which folder on my machine, right?

So this was an example of a Local Server. Now let me give you an example of a Remote Server.

On my machine, I've also installed a GitHub MCP Server, which is a Remote Server. So I'll talk to it and show you. I will say: "Can you list down my top five most starred repositories?"

Now again, Claude will understand that it should use the GitHub MCP server. Look, it automatically picked it up. It's searching my repositories. And here are my top five most starred repositories.

And this is an example of a Remote Server.

So I hope you first understood this distinction - that MCP servers are of two types: Remote and Local.

### Transport Modes for Different Server Types

Now one more very important thing - if you're dealing with a Local Server, then the mode of transport used in your Transport Layer, we call that **STDIO**. And if you're dealing with a Remote Server, then the mode of transport used in your Transport Layer, we call that **HTTP SSE**.

Now what we'll do is discuss both these modes of transport one by one. First, we'll talk about Local Server and STDIO Transport.

---

## STDIO Transport for Local Servers

### What is STDIO?

First of all, what is the full form of STDIO? The full form of STDIO is **Standard Input Output**.

I'm pretty sure you've heard this term at some point. Especially if you've done programming in your college or school days in C++, or Python, or Java - in any language when you do programming, you're taught the concept of STDIO there.

If you haven't studied it, no problem - we'll discuss it from scratch here once.

### The Basic Concept of STDIO

The basic concept of STDIO is that STDIO refers to the built-in streams every program has. And there are two possible streams:

**1. Standard Input (stdin)** - Through which it can take input from the external world

**2. Standard Output (stdout)** - With the help of which it can send output to the external world

So the basic concept is that when you run any program, when it's executing, its process can communicate with the external world in two ways. One way is through Standard Input, through which it can take some input from the external world, and the second way is Standard Output, with the help of which it can send some output to the external world.

Now you're taught this concept in programming because there too you use Standard Input and Standard Output. When you write your first Hello World program, you take input from the keyboard. So for the program, the keyboard is the external world. So you have to take input from the keyboard - we take that through Standard Input. And when you print output on the monitor, the monitor is the external world for your program, so that happens through Standard Output.

### Why STDIO in MCP?

Now why is the concept of STDIO coming in MCP? Because when you work with Local Servers, what does MCP do? MCP very smartly uses STDIO as the Transport Layer between the Client and the Server.

Now the obvious question coming to your mind would be: How? How does this entire thing work?

It's very easy - the entire work happens in three steps.

### Three Steps of STDIO Transport

**Step 1: Host Launches Server as Subprocess**

In the first step, what happens is your Host (AI chatbot) launches your Server as a subprocess on the same machine. So as soon as the Host launches the Server on the same machine as a subprocess, a parent-child relationship is established between the Host and the Server.

And what this means is that your Host gets control of the Server's Standard Input and Output.

**Step 2: Client Sends Messages via stdin**

And now with the help of this control, what does the Host do, or what does the Host's Client do? It very easily sends JSON-RPC messages to the Server's Standard Input.

**Step 3: Server Responds via stdout**

And the Server receives these messages, reads them, processes them, and then sends its output back through Standard Output to the Host.

This is how this entire communication works.

### Live Demo of STDIO

Now I know in theory all this must be sounding theoretical to you - yes, okay, it must be happening this way. But what if I show you a small demo in which I show you all three steps?

Pay attention.

At this point, my setup is such that on my machine, on the desktop, there's a Python file hello.py. And in this Python file, nothing special is written - here's simply this code: first I'm asking for some input from the user, basically I'm asking for their name, and as soon as I get the name, I'm printing "Hello [name]". It's a Hello World program.

Now see how I'll run this program. What will I do? I'll go to my terminal here and write this command: `python3 hello.py`. And as soon as I press enter, my Python program is asking me to type my name. So I typed "Nitish" here, and I pressed enter, and what am I seeing? "Hello Nitish."

**What if I tell you** that just now I showed you these three steps?

So maybe you'll say: How? We've been doing this for years - we run Python files from the command prompt. What's new in this?

What's new is that behind the scenes, you're seeing this entire process.

Let's talk about Step 1: "The Host launches the Server as a subprocess on the same machine." Here, our terminal is working like the Host, and our Python file is working like the Server. And what are we doing? We're launching our Server as a subprocess with the help of the Host.

So as soon as we did this Step 1, my Host (my terminal) got control of my Server's (my Python file's) STDIO.

Now in Step 2, what did I do? I wrote and sent a message to the Server's Standard Input. So here when I wrote "Nitish" and pressed enter, this message went directly to my Python file through Standard Input, because both their Standard Input-Output are connected.

Now my Python file received this input, processed it, and it made its output "Hello Nitish," and it sent that message back through Standard Output to whose side? The terminal's side.

So exactly this same thing happens when you install a Local Server on your own machine. What is my Claude Desktop doing? Behind the scenes, it's starting the File System MCP server, and then it creates a JSON-RPC request and sends it through Standard Input in exactly this way. There, my File System is receiving it, doing its work, extracting output, and sending it back through Standard Output.

And all this work is possible because between Host and Server, there is this parent-child relationship. That was established because the Host started the child (the Server) as a subprocess, and it got control of the Server's Standard Input-Output.

So I really hope I was able to explain to you how this entire thing works.

### Benefits of STDIO Transport

Now you've understood this. Let's quickly discuss once what's the benefit of using STDIO as transport? There are three big benefits:

**Benefit 1: Very Fast Communication**

The communication is very, very fast. Think about it yourself - you're literally exchanging data between two processes on the same machine. Obviously it will be fast. It's not like our server is in some data center in the US. It's on the same machine, and they are literally connected because one process started the other process. So the process of sending the message is very, very fast.

**Benefit 2: Very Secure**

This transport, STDIO, is very, very secure, because here we haven't opened any network ports at all. Everything is happening on the same machine. So any kind of attack happening is not even possible.

**Benefit 3: Simple to Implement**

It is very simple to implement, because all your languages support this STDIO. So actually, implementing this in MCP didn't take much effort.

So I hope you've understood this entire thing, this demo also made sense, and now you're clear on how a Host communicates with a Local Server over STDIO.

---

## HTTP + SSE Transport for Remote Servers

Now let's talk about the second type of servers, which are Remote Servers. And I told you, in the case of Remote Servers, the transport mechanism MCP uses is **HTTP plus SSE**.

### Why HTTP?

Now the primary reason for using HTTP is that think about it - HTTP is the most popular application protocol on the internet. Literally, our Host can reach any server anywhere in the world with the help of HTTP. So this is the most primary reason for using HTTP as a mode of transport for Remote Servers.

### How HTTP Transport Works

Now let's talk once about how exactly this entire transportation is happening, how this entire mechanism is working.

What happens is that in the case of Remote Servers, your Host sends an HTTP request to the Server. And this HTTP request is actually a POST request. In HTTP, I taught you different types of requests you can make - you can do GET, you can do POST, you can do PUT. So here, the request our Host sends is a POST request, and in it, what do we do? We add a JSON payload. And inside that JSON payload, we keep our JSON-RPC messages.

So this is how this entire thing works.

And the good thing is that since we're using HTTP, whatever standard authentication methods are supported with HTTP, we can use all of them here. Like if you need to provide API keys to connect to a particular server, you can very easily provide them using HTTP.

### What is SSE (Server-Sent Events)?

So there's not much to discuss here because we've already discussed quite a lot about HTTP. Yes, the new thing is SSE. So let's discuss once what SSE is.

The full form of SSE is **Server-Sent Events**, and this is kind of an extension of HTTP, you can consider. SSE was created or is being used for streaming.

I taught you about the concept of streaming in LangGraph a few days ago too. When you talk to AI models, the response you want should appear streaming. As I told you, it's a better user experience. So if you want a streaming response from your server, that's what you use SSE for.

### How SSE Works

See, what's written here about what SSE is - technically, by using SSE, our Server can send multiple messages to the Client over a single open connection.

So if at one point my Host/Client is connected to my Server via a connection, then on that connection, with the help of SSE, my Server can send multiple messages to the Client.

So instead of sending one single big JSON, what does our Server do? It starts streaming the data. It starts sending data chunk by chunk. As soon as data is ready, it sends it. So this way, data appears to us as if streaming is happening.

And this is ideal - using SSE is ideal if you're dealing with a long-running task or if you want incremental updates. And think about it - both these things are very important in the AI world.

Long-running tasks obviously happen. Suppose you're dealing with an agent and it's performing a series of tasks, then it will take some time. So you'll want to keep giving updates to your user. As something happens on the server, you'll want to deliver that update to the user.

So for this thing, we use SSE.

So I guess you've understood how Remote Servers and their transport mechanism work.

---

## Transport Agnostic Nature of JSON-RPC

In a nutshell, we've covered both things - we've seen how to work with Local Servers inside the Transport Layer, and we've also seen how to work with Remote Servers.

Now I want to take you back a bit in this lecture. If you remember, when I taught you why we use JSON-RPC in MCP, I gave you one reason there - that one big reason for using JSON-RPC is that JSON-RPC is transport agnostic, which means you can implement it with different types of transports.

Now that you've studied the Transport Layer, I guess this statement is making sense to you now. Think about it - what did we do? We used STDIO transport for Local Servers and HTTP plus SSE for Remote Servers. But in both cases, our way of writing messages was the same - which was JSON-RPC.

And we could do this because JSON-RPC doesn't care by which mode of transport it's being taken from one place to another. It's supporting both modes. You use JSON-RPC with STDIO, use it with HTTP - doesn't matter.

And this was the important requirement in MCP. Anthropic's team knew that some servers would be remote and some servers would be local. If they had used REST API instead of JSON-RPC, they could have done the remote server work, but they couldn't have dealt with local servers, because HTTP wouldn't work locally. You would have to set up a web server on your machine for local servers too, which would itself be hectic, and you know there's a lot of additional complexity in that.

That's why they chose JSON-RPC, which is working with local servers with STDIO, working with remote servers with HTTP, and if in the future there's a need for another mode of transport - suppose WebSockets - then JSON-RPC will work with that too.

So this is the brilliance of MCP's architecture - that these people separated the Data Layer and Transport Layer. Tomorrow, if you even change the Transport Layer, bring some new transport, you still don't need to make any changes in your Data Layer.

And this is one of the most important things about MCP architecture.

So I really hope I was able to convince you of this point. This was an important point. We should think a bit like the people who built all these things, so you can answer better questions during your interviews.

---

## Final MCP Architecture Summary

So here is our final MCP architecture - whatever we've studied in this video so far, you'll see everything in this one single diagram.

So let's summarize once more before ending the video.

We have a Host, which is basically an AI chatbot that takes messages from users and sends them to an LLM. Now to do some work, it needs external servers. But this Host cannot connect directly to these servers. For this, it keeps Clients. So for every server that you have, you have a Client. There's a one-on-one relationship between Client and Server.

Servers are of two types - one is your Local servers that are running on the same machine, and one is Remote servers that are running on another machine on the internet.

Whatever server it is, inside them there are three Primitives: Tools, Resources, and Prompts. These are the three things the Server offers to the Host.

Now the communication happening between Client and Server is happening using JSON-RPC 2.0. And the messages being transmitted between them - the medium for transmitting them is STDIO for Local Servers and HTTP SSE for Remote Servers.

This is the entire MCP architecture.

And I feel like I've built this architecture for you very much from first principles. We started from the fundamental version, the most basic version. Gradually we kept bringing refinements to it, kept bringing them, and now finally we're at this place where we have the complete MCP architecture in front of us.

And I'm pretty sure if you've watched the video up to here, you'll be able to explain each of these components to anyone.

---

## Conclusion

So with that, I will conclude this video on MCP Architecture. A lot of effort went into this video. I really hope all this effort didn't go to waste and you've understood MCP's architecture well.

If you've understood MCP's architecture well, that's a very good thing, because in future videos, you'll then be able to visualize things, and that's very important.

So if you liked this video, please like it. If you haven't subscribed to the channel, please subscribe. See you in the next video. Bye!