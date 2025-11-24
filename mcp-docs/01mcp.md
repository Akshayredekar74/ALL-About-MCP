# MCP (Model Context Protocol) 

## The MCP Trilogy Structure

A mini-playlist dedicated to MCP consists of three videos. The first video, "The WHY," focuses on explaining why MCP was introduced and what problem it solves. The second video, "The WHAT," provides a deep dive into the architecture - covering MCP servers, clients, hosts, and how these components interact. The third video, "The HOW," demonstrates actual coding implementations and teaches step-by-step how to implement MCP in projects.

## Why This Trailer Exists

Before diving into three information-dense technical videos, the goal is to inspire the audience by showcasing a real project built using MCP. If students can see how a significant problem can be solved easily with MCP, they'll be more motivated to study the upcoming videos more deeply.

## The Problem Statement - Staying Updated in AI

AI is growing at an extremely rapid pace. Every day, new products are launched, new libraries are released, and new research papers are published. If someone creates a roadmap today to become an AI expert over six months, within just one or two months, many topics will become obsolete and new topics will emerge. This is a massive problem for both students and experienced professionals in keeping up with AI development.

## The Newsletter Solution

One effective strategy for staying updated is subscribing to AI newsletters. Reading at least one newsletter daily helps maintain awareness of important developments in AI. The idea emerged to start a CampusX AI newsletter, but this comes with challenges - extensive daily research is needed, content must be well-written, and design work is required. Time constraints make this difficult to execute.

## The MCP Breakthrough

The thought occurred - what if this newsletter problem could be solved with MCP? Over three days, the focus was on creating an AI newsletter with the help of MCP and AI. The research would be done through AI, the content creation through AI, and the design through AI. The entire newsletter creation process would be automated.

## Step One - Defining the Newsletter Structure

Nine sections were planned for the newsletter:
1. Introduction - building curiosity
2. Big Story of the Week - significant news that shook the AI world
3. Three to Five Quick Updates - important but not groundbreaking news
4. Top Research Papers - summaries and download links
5. GitHub Repositories - top AI-related repos of the week
6. Tutorial - a five-minute practical learning piece
7. Top AI Products - new launches of the week
8. Top Tweets - what leading personalities are discussing
9. Closing Notes - summary and teaser for next newsletter

## Step Two - Defining the Creation Process

Three stages in the creation process:

**Stage One - Research**: The AI tool goes to different sources and performs research based on prompts, preparing notes for each research area.

**Stage Two - Editing**: All different notes from various sources are accumulated and edited into a final draft structure.

**Stage Three - Designing**: The draft is converted into a UI and properly designed.

## The Tools and Technology Stack

Claude was chosen as the main AI because MCP came from Anthropic, giving Claude the strongest MCP support. Six to seven tools are being used: Git, web search, Google Drive, ArXiv, Gmail, Product Hunt, and Twitter. Claude is connected with these tools through MCP.

## Research Phase - Part One: Topic Identification

Claude AI is given a detailed prompt with two instructions. First, fetch two files from Google Drive:
- "Content Ideas" - list of topics for the newsletter
- "Performance Data" - response data from past newsletters (open rate, click rate, average read time)

Claude also accesses the email account to study feedback mails. Based on these three sources, it determines what to research.

## Research Phase - Part Two: Conducting the Research

Claude is sent to five different places:
1. Web search - fetch important news
2. GitHub - find trending repositories
3. Product Hunt - discover trending products
4. ArXiv - fetch trending research papers
5. Twitter - determine what leading personalities are discussing

From each place, notes are generated in markdown files. Five research documents arrive on the desktop.

## The Editing Phase

Claude is given a prompt to read all research documents and fetch a sample newsletter from Google Drive. The sample has the exact structure with all nine sections. Claude converts all research documents into a final draft based on this format and saves it on the desktop.

## The Designing Phase

Claude is instructed to fetch the final draft document and design it based on provided UI specifications. The design is in the form of an HTML page. At the end, an HTML file is saved in the same folder, ready to be sent via Mailchimp.

## The Live Setup and Demo

Claude Desktop has all MCP tools available: web search, drive search, Gmail search, calendar search, ArXiv, local file system control, GitHub, Notion, Product Hunt, and Twitter.

Three prompts will be used - one for Research Phase, one for Editing Phase, and one for Designing Phase.

## Research Phase Execution

The prompt instructs: "You are an AI newsletter research agent. Your task is to generate fresh newsletter content by combining past performance insights, content ideas, audience feedback, and community trends."

Instructions include:
- Read two files from Google Drive
- Check recent mails
- Find research papers on ArXiv
- Conduct GitHub research
- Conduct Product Hunt research
- Conduct Twitter research
- Save all files on desktop

Claude executes each step, reading source files, checking emails, running analysis, and conducting parallel research across all five platforms. Five files are created on the desktop with all research.

## Verifying the Research Output

The desktop folder contains five files:
1. Web research - Big Story and Quick Updates with links
2. Research papers - descriptions and impact
3. Git repos - top repos with stars and links
4. AI Products - five products listed
5. Top Tweets - five tweets fetched

## Editing Phase Execution

The prompt states: "You are an AI Newsletter Assembly Agent. Your task is to create this week's AI newsletter using the research material and the sample template from Google Drive."

Instructions:
- Read five research files from desktop
- Read sample newsletter template from Google Drive
- Generate newsletter with smooth transitions and engaging tone
- Save as markdown file on desktop

Claude reads files, fetches the sample, and assembles the complete newsletter with all nine sections.

## Designing Phase Execution

The prompt says: "You are an Email Template Builder Agent. Convert my finalized weekly newsletter markdown into a production-ready HTML email."

Input: Read final draft from desktop
Output: Newsletter in HTML and plain text formats

Design specifications include layout, styling, content mapping, and deliverability requirements. Claude generates the complete HTML with proper links and formatting.

## Examining the Final Product

The HTML file displays:
- Introduction section
- Big Story with links
- Quick Updates with four news items
- Top Research Papers
- Top GitHub Repos
- Learning Corner tutorial
- Top AI Products
- Tweets opening on X
- Closing Notes

All links work correctly, creating a complete, professional newsletter.

## The Most Exciting Part - The Code

On Claude's Developer Page, MCP servers are added through a config file. For each MCP tool, only configuration code in JSON format needs to be written. No function calls or API calls are required - just provide configuration to Claude Desktop, and MCP servers handle the rest.

If there are changes in any MCP server tomorrow, no code changes are needed. Just the configuration code allows access to all tools, enabling Claude to create end-to-end solutions like this newsletter.

## Final Questions and Next Steps

Two questions: Is MCP interesting? Is there any problem statement MCP can solve? Would subscribing to a weekly AI newsletter generated with AI's help be valuable?

In the next three videos, everything about MCP will be explained - why it's needed, how it works at the architecture level, and practical implementation. Custom MCP servers and clients will be built, solving different problem statements. This is powerful technology that will make anyone more capable in today's world.