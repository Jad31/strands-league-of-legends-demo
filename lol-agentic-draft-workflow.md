# League of Legends Agentic Draft Workflow

## Overview

An AI-powered draft system for League of Legends that simulates real-time champion selection using multiple specialized agents. Each agent represents a specific role (Top, Jungle, Mid, Bottom, Support) and makes strategic picks and bans based on comprehensive data analysis.

**Critical Requirements:**

- **A2A Protocol (Agent-to-Agent)**: Mandatory for all agent communication and coordination
- **Dedicated Data Agents**: MCP and RAG queries handled by specialized data agents, not directly by role agents
- **Agent Count**: 15 agents total
  - 10 role agents (5 Blue team + 5 Red team)
  - 2 coach agents (1 per team)
  - 1 orchestrator agent
  - 2 data agents (Statistics + Knowledge)

---

## Development Roadmap: 4 Iterations

This workflow is complex and requires incremental development. Below is a structured approach from MVP to full implementation.

### Iteration 1: Single Team, Single Role (MVP)

**Goal**: Prove the core concept with minimal complexity

**Scope:**

- 1 role agent from Blue team (e.g., Blue Mid Lane agent)
- 1 coach agent (Blue Coach - simplified)
- 1 data agent (Statistics Agent with hardcoded data)
- **A2A protocol** for agent communication (even with just 3 agents)
- Static data (no MCP/RAG - just hardcoded champion pool)
- No timing constraints (no 30-second limit)
- No confidence scoring
- Simple scenario: Single pick from 5 champion options
- No bans, just one pick

**Components:**

- One Blue Mid Lane agent (role agent)
- One Blue Coach agent (provides strategic guidance)
- One Statistics Agent (data agent with embedded data)
- A2A communication between all three
- Simple decision logic: "Pick highest win rate champion that fits strategy"

**Communication Flow:**

```
BlueMidAgent → BlueCoach: "What strategy should I follow?"
BlueCoach → BlueMidAgent: "We need AP damage, pick control mage"
BlueMidAgent → StatisticsAgent: "Get win rates for control mages"
StatisticsAgent → BlueMidAgent: "Orianna: 52%, Syndra: 51%, Azir: 49%"
BlueMidAgent → BlueCoach: "I recommend Orianna"
BlueCoach → BlueMidAgent: "Approved, lock it in"
BlueMidAgent: Makes decision and logs reasoning
```

**Success Criteria:**

- A2A protocol working between 3 agents
- Mid agent receives strategic guidance from coach
- Mid agent successfully requests and receives data
- Mid agent selects a champion based on coach strategy + data
- Agent provides reasoning for selection
- Basic Strands agent + python-sdk + A2A integration works

**Technical Stack:**

```python
# Statistics Agent with embedded data
class StatisticsAgent:
    def __init__(self):
        self.champions = [
            {"name": "Orianna", "win_rate": 52.0, "role": "mid", "type": "control"},
            {"name": "Syndra", "win_rate": 51.0, "role": "mid", "type": "control"},
            {"name": "Zed", "win_rate": 50.5, "role": "mid", "type": "assassin"},
            # ... 5-10 more champions
        ]

    async def handle_query(self, query):
        if query.type == "get_win_rates":
            return self.get_win_rates(query.filters)

# Blue Coach Agent
class BlueCoachAgent:
    async def provide_strategy(self, context):
        # Simple strategy: "Need AP" or "Need AD"
        return {"strategy": "control_mage", "reason": "Team needs AP"}

# Blue Mid Lane Agent
class BlueMidAgent:
    async def make_pick(self):
        # Get strategy from coach
        strategy = await self.query_coach({"type": "get_strategy"})

        # Request data via A2A
        data = await self.query_statistics_agent({
            "type": "get_win_rates",
            "filters": {"role": "mid", "type": strategy["strategy"]}
        })

        # Make decision
        best_champ = max(data, key=lambda x: x['win_rate'])
        return best_champ
```

**Deliverables:**

- Working A2A communication between 3 agents
- Coach → Role agent strategic guidance
- Role agent → Data agent queries
- Basic logging of decision process and A2A messages
- Documentation of learnings

---

### Iteration 2: Full Draft (Both Teams, No Timing)

**Goal**: Implement complete draft with all agents

**Scope:**

- 10 role-specific agents (5 Blue + 5 Red)
- 2 coach agents (Blue Coach + Red Coach)
- 1 orchestrator agent
- 2 data agents (Statistics + Knowledge)
- **A2A protocol** for all agent communication
- Static champion pool expanded (50+ champions in data agents)
- Complete draft flow with 2 ban phases + 2 pick phases
- Still no timing constraints (focus on coordination)
- Still no confidence scoring

**Agent Count: 15 total**

- 10 role agents (5 per team)
- 2 coach agents (1 per team)
- 1 orchestrator
- 2 data agents

**Components:**

- Orchestrator manages complete draft flow
- Coach agents coordinate ban phases and team strategy
- Role agents pick for their positions
- Role agents query data agents via A2A for information
- Team-specific communication channels (Blue/Red isolation)
- Agents can see previous picks/bans (public information)
- Simple synergy rules coordinated by coach agents

**A2A Communication Patterns:**

```
# Ban Phase 1
Orchestrator → BlueCoach: "Ban phase 1, select 3 targets"
BlueCoach → (Blue Agents): "What should we ban?"
BlueTopAgent → BlueCoach: "Ban K'Sante - OP top"
BlueMidAgent → BlueCoach: "Ban Azir - high priority mid"
BlueCoach → StatisticsAgent: "Confirm ban priorities"
BlueCoach → Orchestrator: "Banning: K'Sante, Azir, Maokai"

# Pick Phase
Orchestrator → BlueCoach: "Blue first pick"
BlueCoach → (Blue Agents): "Who should we prioritize?"
BlueCoach → BlueMidAgent: "You pick first, take Orianna"
BlueMidAgent → StatisticsAgent: "Get Orianna matchup data"
BlueMidAgent → Orchestrator: "I pick Orianna"
Orchestrator → (All Agents): "Blue picked: Orianna (Mid)"

# Red Team Response
RedCoach → (Red Agents): "Blue picked Orianna, adjust strategy"
```

**Draft Flow:**

```
Ban Phase 1: 3 bans per team (6 total)
Pick Phase 1: B1 → R2 → B2 → R1 (5 picks)
Ban Phase 2: 2 bans per team (4 total, 10 total overall)
Pick Phase 2: B2 → R2 (4 picks, 10 total)
```

**Success Criteria:**

- All 15 agents successfully coordinate via A2A
- Orchestrator correctly manages complex draft flow
- Coach agents effectively coordinate team strategy
- Role agents successfully query data agents
- Complete 5v5 team compositions generated
- Bans are strategic and not redundant
- A2A message logs are clear and traceable
- Team communication privacy maintained

**Technical Challenges:**

- Multi-agent A2A coordination with 15 agents
- Draft state management with 2 ban phases
- Ensuring agents don't pick banned/taken champions
- Coach agent strategic reasoning
- Team-specific communication channels
- Handling concurrent data queries from multiple agents

**Deliverables:**

- Full multi-agent orchestration system with A2A
- Complete draft flow implementation
- Coach agent strategic coordination
- Draft state tracking and broadcasting
- Data agent query/response system
- Team composition validation
- A2A message logging and debugging tools
- Complete draft visualization

---

### Iteration 3: Data Integration + Confidence Scoring

**Goal**: Add external data and intelligent timing mechanism

**Scope:**

- Same 8 agents, but now data agents connect to real MCP/RAG
- **A2A protocol** remains mandatory for all communication
- Data agents now query actual MCP servers and RAG systems
- Implement confidence score system
- Add 30-second timing constraints
- Add ban phase (3 bans per team)
- Iterative pick refinement

**Components:**

- **Statistics Agent → MCP Server**: Connect to LoL data API or static JSON files

  - Win rates, pick rates, ban rates
  - Patch-specific data
  - Pro play vs. solo queue statistics

- **Knowledge Agent → RAG System**: Vector database with champion knowledge

  - Champion descriptions and abilities
  - Ability interactions and combos
  - Matchup matrix (who counters who)
  - Synergy recommendations

- **Confidence Scoring**: Implement the system described earlier

  - Initial quick pick (60%+ confidence)
  - Iterative refinement via repeated A2A queries to data agents
  - Auto-lock at 85%+ or timeout

- **Ban Phase**: Simplified banning
  - Each agent bans 1 champion (top 3 roles)
  - Based on ban rate + power level from Statistics Agent

**A2A Communication Flow with Real Data:**

```
TopAgent → StatisticsAgent: "Get top lane win rates for patch 14.23"
StatisticsAgent → [MCP Query] → External API
StatisticsAgent → TopAgent: "{Aatrox: 51.2%, Ornn: 50.8%, ...}"

TopAgent → KnowledgeAgent: "Get Aatrox abilities and matchups"
KnowledgeAgent → [RAG Query] → Vector DB
KnowledgeAgent → TopAgent: "Aatrox abilities: {...}, Counters: Vayne, Fiora, ..."

TopAgent → Orchestrator: "Selecting Aatrox, confidence: 72%"
[... 5 seconds pass ...]
TopAgent → KnowledgeAgent: "Does Aatrox synergize with [Lee Sin, Orianna]?"
TopAgent → Orchestrator: "Locking Aatrox, confidence: 88%"
```

**Draft Flow:**

```
Ban Phase 1: 3 bans per team (6 total)
Pick Phase 1: Snake draft
  Blue: Pick 1 (B1)
  Red: Pick 2 (R1, R2)
  Blue: Pick 2 (B2, B3)
  Red: Pick 1 (R3)
Ban Phase 2: 2 bans per team (4 total - 10 total bans overall)
Pick Phase 2: Final picks
  Blue: Pick 2 (B4, B5)
  Red: Pick 2 (R4, R5)
```

**Success Criteria:**

- Statistics Agent successfully queries MCP servers
- Knowledge Agent successfully queries RAG system
- Role agents make effective use of real data via A2A
- Confidence scoring works within 30s time limit
- Agents never timeout
- Ban phase completes successfully
- Data queries are optimized (caching, parallel requests)

**Technical Challenges:**

- MCP server setup and connection management
- RAG chunking strategy for champion data
- Async timing management with A2A communication
- Confidence calculation algorithm
- Data agent query optimization and caching
- Handling data retrieval failures gracefully
- Balancing query depth vs. time constraints

**Deliverables:**

- Functional MCP integration in Statistics Agent
- Functional RAG integration in Knowledge Agent
- Confidence scoring system with A2A refinement loop
- Timed draft simulation (30s per pick)
- Ban + Pick phases working
- Data caching layer in data agents
- Error handling for failed data queries

---

### Iteration 4: Full Strategic Depth (Complete Workflow)

**Goal**: Production-ready system with advanced features

**Scope:**

- Add Meta Analysis Agent (9 agents total now)
- Advanced strategic reasoning
- Multiple data sources (pro play, solo queue, patch notes)
- Agent-to-agent strategic communication via A2A
- Counter-pick prediction
- Post-draft analysis
- Meta adaptation
- Full draft timing (all 10 bans + picks)

**Agent Count: 9 total**

- 5 role agents
- 1 orchestrator agent
- 1 statistics agent (enhanced with multiple data sources)
- 1 knowledge agent (enhanced RAG with deep matchup data)
- 1 meta analysis agent (NEW - trend analysis and strategy)

**Components:**

- **Enhanced Data Integration:**

  - Statistics Agent connects to multiple MCP servers:

    - Pro play databases (LCK, LPL, LEC, LCS)
    - Solo queue trends by ELO
    - Patch note changes
    - Historical draft patterns

  - Knowledge Agent with expanded RAG:

    - Deep matchup analysis
    - Champion ability interactions
    - Team composition archetypes
    - Flex pick identification

  - Meta Analysis Agent (NEW):
    - Analyzes trends across patches via A2A queries to Statistics Agent
    - Identifies emerging strategies
    - Predicts upcoming meta shifts
    - Provides macro-level insights to role agents

- **Strategic Layer via A2A:**

  - Agents share composition intent via A2A broadcast
  - Example: `JungleAgent → (All): "Planning early game aggression comp"`
  - Flex pick identification and coordination
  - Counter-pick priority scoring shared between agents
  - Team fight power estimation (queried from Meta Analysis Agent)

- **Advanced Orchestrator:**

  - Predicts enemy picks based on patterns (queries Meta Analysis Agent)
  - Suggests priority picks across roles via A2A
  - Manages "contested picks" (both teams want same champ)
  - Coordinates team strategy through A2A broadcasts

- **Post-Draft Analysis:**
  - Win probability estimation (from Meta Analysis Agent)
  - Key matchups breakdown (from Knowledge Agent)
  - Strategic recommendations per role
  - Team composition strengths/weaknesses

**A2A Communication Patterns (Advanced):**

```
# Strategic coordination
JungleAgent → (All Role Agents): "I'm picking early game jungler, need lane priority"
TopAgent → JungleAgent: "Acknowledged, will pick lane dominant champion"

# Meta analysis queries
TopAgent → MetaAnalysisAgent: "What's the current top lane meta strategy?"
MetaAnalysisAgent → TopAgent: "Tank meta dominant, 55% win rate on engage tanks"

# Opponent prediction
Orchestrator → MetaAnalysisAgent: "Predict enemy next pick based on [Ornn, Lee Sin]"
MetaAnalysisAgent → Orchestrator: "High probability: Mid lane carry (70%), likely Azir or Orianna"

# Data aggregation
MidAgent → StatisticsAgent: "Compare pro play vs solo queue for [Azir, Syndra, Orianna]"
StatisticsAgent → [Multiple MCP Queries] → Multiple data sources
StatisticsAgent → MidAgent: "Pro: Azir (60% presence), Solo: Syndra (52% WR)"

# Post-draft analysis
Orchestrator → MetaAnalysisAgent: "Analyze draft: Blue[...] vs Red[...]"
MetaAnalysisAgent → [Queries Statistics + Knowledge Agents]
MetaAnalysisAgent → Orchestrator: "Win probability: Blue 54%, key: Bot matchup"
```

**Draft Flow:**

```
Ban Phase 1: 3 bans per team
Pick Phase 1: First rotation
  Blue: B1
  Red: R1, R2
  Blue: B2, B3
  Red: R3
Ban Phase 2: 2 bans per team (targeted bans based on revealed picks)
Pick Phase 2: Final rotation
  Blue: B4, B5
  Red: R4, R5
```

**Success Criteria:**

- Agents demonstrate strategic thinking beyond win rates
- Team compositions are coherent and synergistic
- System handles edge cases (flex picks, unexpected bans)
- Post-draft analysis is insightful
- Performance matches or exceeds Diamond-level drafting
- A2A message flow is efficient and purposeful
- Meta Analysis Agent provides valuable strategic insights

**Advanced Features:**

- **Opponent Modeling**: Meta Analysis Agent learns from enemy ban/pick patterns
- **Meta Adaptation**: Automatic adjustment to patch changes via Statistics Agent
- **Multi-scenario Simulation**: Meta Analysis Agent can simulate draft paths
- **Explanation Generation**: Every agent provides detailed reasoning via A2A logs

**Deliverables:**

- Complete production system with 9 coordinated agents
- Comprehensive A2A message logging and visualization
- Performance benchmarks vs. real drafts
- Full documentation and deployment guide
- Meta Analysis Agent with predictive capabilities
- Advanced caching and optimization in all data agents
- Monitoring dashboard for agent performance

---

## Recommended Iteration Timeline

- **Iteration 1**: 1-2 weeks (learning curve with Strands + basic proof of concept)
- **Iteration 2**: 2-3 weeks (multi-agent coordination is tricky)
- **Iteration 3**: 3-4 weeks (data integration + timing is complex)
- **Iteration 4**: 4-6 weeks (polish and advanced features)

**Total**: ~3-4 months for complete system

---

## Current Document Scope

The remainder of this document describes the **complete vision (Iteration 4)**. Use it as a north star while building iteratively. Each iteration should move closer to this final architecture.

---

## Architecture

### Agent Structure

#### Role-Specific Agents (10 agents total - 5 per team)

**Blue Team (5 agents):**

- **Blue Top Lane Agent**: Specializes in top lane champion pool and matchups
- **Blue Jungle Agent**: Focuses on jungle champions and map control strategy
- **Blue Mid Lane Agent**: Handles mid lane champions and roaming potential
- **Blue Bottom Lane Agent**: Manages ADC champion selection and scaling
- **Blue Support Agent**: Controls support picks and team composition synergy

**Red Team (5 agents):**

- **Red Top Lane Agent**: Specializes in top lane champion pool and matchups
- **Red Jungle Agent**: Focuses on jungle champions and map control strategy
- **Red Mid Lane Agent**: Handles mid lane champions and roaming potential
- **Red Bottom Lane Agent**: Manages ADC champion selection and scaling
- **Red Support Agent**: Controls support picks and team composition synergy

#### Coach Agents (2 agents - 1 per team)

- **Blue Coach Agent**: Strategic oversight for Blue team
  - Coordinates team composition strategy
  - Prioritizes target bans based on enemy threats
  - Suggests priority picks and flex picks
  - Maintains team synergy across draft phases
- **Red Coach Agent**: Strategic oversight for Red team
  - Same responsibilities as Blue Coach
  - Adapts strategy based on Blue team's picks
  - Manages response picks and counter-picks

**Why Coach Agents?**

- Provides macro-level strategic thinking
- Coordinates across role agents for team composition
- Manages ban priorities (especially in 2nd ban phase)
- Prevents role agents from tunnel-visioning on individual matchups
- Simulates real team coaching during draft

#### Orchestrator Agent (1 agent)

- Manages draft phase timing and turn order
- Enforces pick/ban rules and constraints
- Coordinates between all agents via A2A protocol
- Tracks draft state (picks, bans, remaining time)
- Determines when each agent should act
- Ensures draft follows modern LoL rules (5 bans per team, 2 ban phases)

#### Data Agents (2-3 agents)

These agents serve as specialized interfaces to data sources, responding to queries from role agents:

- **Statistics Agent**:
  - Queries MCP servers for win rates, ban rates, pick rates
  - Provides patch-specific performance data
  - Handles pro play vs. solo queue data requests
- **Knowledge Agent**:
  - Queries RAG system for champion abilities, matchups, synergies
  - Returns relevant strategic information
  - Provides counter-pick recommendations
- **Meta Analysis Agent** (optional for later iterations):
  - Analyzes trends across patches
  - Identifies emerging strategies
  - Provides macro-level insights

**Why Dedicated Data Agents?**

- **Separation of concerns**: Role agents focus on decision-making, data agents handle retrieval
- **Caching & optimization**: Data agents can cache frequent queries
- **Parallel processing**: Multiple role agents can query simultaneously
- **Consistent formatting**: Data agents standardize responses
- **Rate limiting**: Centralized control over external API calls

### Communication Protocol: A2A (Agent-to-Agent)

All inter-agent communication MUST use the A2A protocol. This is mandatory for:

**Role Agent ↔ Orchestrator:**

```
BlueTopAgent → Orchestrator: "Ready to pick"
Orchestrator → BlueTopAgent: "Your turn, 30 seconds, current state: {...}"
BlueTopAgent → Orchestrator: "Selected Aatrox, confidence: 72%"
Orchestrator → BlueTopAgent: "Acknowledged, continue refining"
BlueTopAgent → Orchestrator: "Locking Aatrox, confidence: 88%"
```

**Role Agent ↔ Coach Agent (Team Strategy):**

```
BlueTopAgent → BlueCoach: "Considering Aatrox or Ornn, what fits our comp?"
BlueCoach → BlueTopAgent: "We need frontline, Ornn preferred. Aatrox if you need lane prio"

BlueCoach → (All Blue Agents): "Team strategy: Early game pressure comp, need lane priority"
BlueJungleAgent → BlueCoach: "Acknowledged, picking early game jungler"
```

**Coach Agent ↔ Orchestrator (Ban Management):**

```
Orchestrator → BlueCoach: "Ban phase 1: Select 3 targets"
BlueCoach → StatisticsAgent: "What are highest priority bans this patch?"
BlueCoach → (Blue Team Agents): "Ban suggestions needed from each role"
BlueTopAgent → BlueCoach: "Ban Darius - oppressive in lane"
BlueCoach → Orchestrator: "Banning: Darius, K'Sante, Maokai"
```

**Role Agent ↔ Data Agents:**

```
BlueTopAgent → StatisticsAgent: "Get win rates for [Aatrox, Ornn, K'Sante] in patch 14.23"
StatisticsAgent → BlueTopAgent: "{Aatrox: 51.2%, Ornn: 50.8%, K'Sante: 49.1%}"

BlueCoach → KnowledgeAgent: "What team comps counter [Orianna, Lee Sin, Lucian]?"
KnowledgeAgent → BlueCoach: "Dive comps with: Malphite, Jarvan IV, Yasuo work well"
```

**Cross-Team Observation (Read-Only):**

```
RedCoach → Orchestrator: "What did Blue team just pick?"
Orchestrator → RedCoach: "Blue picked: Aatrox (Top), Lee Sin (Jungle)"
RedCoach → (Red Team Agents): "They're going early game, adjust accordingly"
```

**Team-Specific Channels:**

- Blue team agents communicate on "Blue Channel"
- Red team agents communicate on "Red Channel"
- Coach agents can see enemy picks but not enemy communications
- Orchestrator broadcasts public information to both teams

**A2A Protocol Benefits:**

- Structured message passing
- Asynchronous communication
- Message history and traceability
- Built-in error handling
- Event-driven coordination
- Team-specific privacy (agents can't see enemy strategy discussions)

### Data Integration via MCP & RAG

**Important**: Role agents do NOT directly query MCP servers or RAG systems. Instead, they communicate with dedicated **Data Agents** via A2A protocol who handle all data retrieval.

#### Data Flow Architecture

```
Role Agent → (A2A) → Statistics Agent → (MCP) → External Data Sources
Role Agent → (A2A) → Knowledge Agent → (RAG) → Vector Database
```

#### External Data Sources (Accessed via MCP by Statistics Agent)

- **Win Rate Statistics**: Champion performance across patches
- **Ban Rate Analytics**: Popular bans and meta trends
- **Pro Play Data**: Competitive picks, bans, and strategies
- **Solo Queue Data**: Ranked ladder statistics and trends
- **Patch Notes**: Current balance changes and meta shifts

#### Internal Data (Accessed via RAG by Knowledge Agent)

- **Champion Database**: Complete list with abilities, stats, and roles
- **Matchup Matrix**: Lane matchup advantages/disadvantages
- **Synergy Data**: Champion combinations and team composition analysis
- **Counter Picks**: Champion-specific counters and weaknesses

#### Data Agent Responsibilities

**Statistics Agent:**

- Maintains connections to MCP servers
- Caches frequently requested statistics
- Handles rate limiting for external APIs
- Formats data consistently for role agents
- Aggregates data from multiple sources

**Knowledge Agent:**

- Manages RAG vector database connections
- Performs semantic search on champion knowledge
- Provides context-aware responses
- Handles champion ability lookups
- Returns matchup information

**Benefits of This Architecture:**

- Role agents stay focused on strategy
- Data retrieval is centralized and optimized
- Easy to add new data sources without changing role agents
- Better error handling and retry logic
- Consistent data formatting across all queries

## Workflow Process

### Phase 1: Initialization

1. Orchestrator agent initializes draft state
2. Role agents (10 total) connect to MCP data sources via data agents
3. Coach agents connect and prepare strategic frameworks
4. RAG systems index champion and meta data
5. Draft parameters set (Blue/Red side, patch version)
6. Team channels established for private communication

### Phase 2: First Ban Phase (3 bans per team)

1. **Blue Team Bans (3 champions)**

   - Orchestrator signals Blue Coach to coordinate bans
   - Blue Coach consults with role agents via A2A
   - Each role agent suggests priority bans from their perspective
   - Blue Coach queries StatisticsAgent for ban rates and power picks
   - Blue Coach decides final 3 bans (typically targeting OP champions)
   - Orchestrator validates and locks bans

2. **Red Team Bans (3 champions)**
   - Same process as Blue team
   - Red Coach can see Blue's bans and adjust strategy
   - Red Coach decides final 3 bans

**Total: 6 champions banned**

### Phase 3: First Pick Phase

**Snake Draft Format: Blue 1 → Red 2 → Blue 2 → Red 1**

1. **Blue First Pick (B1)**

   - Orchestrator signals appropriate Blue role agent
   - Blue Coach provides strategic guidance
   - Agent uses confidence scoring system (described earlier)
   - Agent queries data agents for information
   - Agent makes pick within 30 seconds

2. **Red Double Pick (R1, R2)**

   - Orchestrator signals two Red role agents
   - Red Coach coordinates which roles pick and counter-strategy
   - Both agents work simultaneously (or sequentially)
   - Each has 30 seconds per pick

3. **Blue Double Pick (B2, B3)**

   - Same as Red double pick
   - Blue Coach adjusts based on Red's picks

4. **Red Second Pick (R3)**
   - Red completes first rotation
   - Strategic pick based on revealed information

### Phase 4: Second Ban Phase (2 bans per team)

**This is crucial for targeted counter-picks**

1. **Blue Team Bans (2 champions)**

   - Blue Coach analyzes Red's composition
   - Consults with remaining role agents
   - Targets specific threats or key picks Red might want
   - Example: "They have engage comp, ban Yasuo to prevent follow-up"

2. **Red Team Bans (2 champions)**
   - Same strategic process
   - Red Coach can see Blue's additional bans
   - Bans to protect their remaining picks or deny counters

**Total additional: 4 champions banned (10 total across both phases)**

### Phase 5: Final Pick Phase

**Blue 2 → Red 2**

1. **Blue Final Picks (B4, B5)**

   - Usually: Bot lane + remaining role
   - Blue Coach coordinates final composition
   - Agents consider full team synergy
   - Last picks often counter-picks

2. **Red Final Picks (R4, R5)**
   - Red gets last pick advantage
   - Can counter-pick Blue's final selections
   - Red Coach ensures composition is complete

### Phase 6: Post-Draft Analysis

1. Orchestrator compiles final team compositions
2. Coach agents provide strategic analysis
3. Meta Analysis Agent (in Iteration 4) evaluates draft
4. System outputs:
   - Complete draft breakdown
   - Win probability estimation
   - Key matchups to watch (Top, Mid, Bot, Jungle matchups)
   - Strategic notes for each role
   - Team composition strengths/weaknesses
   - Win conditions for each team

**Complete Draft Timeline:**

- Ban Phase 1: ~3 minutes (3 bans × 30s per team × 2 teams)
- Pick Phase 1: ~2.5 minutes (5 picks × 30s)
- Ban Phase 2: ~2 minutes (2 bans × 30s per team × 2 teams)
- Pick Phase 2: ~2 minutes (4 picks × 30s)
- **Total: ~9-10 minutes for complete draft**

## Technical Implementation

### A2A Protocol Implementation

**Message Structure:**

```python
class A2AMessage:
    sender: str          # Agent ID
    receiver: str        # Agent ID or "broadcast"
    message_type: str    # "query", "response", "notification", "command"
    content: dict        # Message payload
    timestamp: float
    correlation_id: str  # For tracking request-response pairs

# Examples:
{
    "sender": "top_agent",
    "receiver": "statistics_agent",
    "message_type": "query",
    "content": {
        "query_type": "win_rates",
        "champions": ["Aatrox", "Ornn", "K'Sante"],
        "patch": "14.23"
    },
    "timestamp": 1234567890.123,
    "correlation_id": "top_pick_001"
}
```

**A2A Handler in Each Agent:**

```python
class BaseAgent:
    def __init__(self, agent_id):
        self.agent_id = agent_id
        self.message_queue = asyncio.Queue()

    async def send_message(self, receiver, message_type, content):
        """Send A2A message to another agent"""
        message = A2AMessage(
            sender=self.agent_id,
            receiver=receiver,
            message_type=message_type,
            content=content,
            timestamp=time.time(),
            correlation_id=generate_correlation_id()
        )
        await self.a2a_bus.publish(message)
        return message.correlation_id

    async def wait_for_response(self, correlation_id, timeout=5.0):
        """Wait for response to a query"""
        start_time = time.time()
        while time.time() - start_time < timeout:
            message = await self.message_queue.get()
            if message.correlation_id == correlation_id:
                return message.content
        raise TimeoutError(f"No response for {correlation_id}")

    async def handle_message(self, message):
        """Override in subclasses to handle incoming messages"""
        pass
```

### Data Agent Architecture

**Statistics Agent:**

```python
class StatisticsAgent(BaseAgent):
    def __init__(self):
        super().__init__("statistics_agent")
        self.mcp_clients = {
            "riot_api": MCPClient("riot_api_server"),
            "proplay_db": MCPClient("proplay_server"),
            "soloq_db": MCPClient("soloqueue_server")
        }
        self.cache = TTLCache(maxsize=1000, ttl=300)  # 5 min cache

    async def handle_message(self, message):
        if message.message_type == "query":
            query_type = message.content.get("query_type")

            if query_type == "win_rates":
                result = await self.get_win_rates(
                    message.content["champions"],
                    message.content.get("patch")
                )
                await self.send_response(message, result)

            elif query_type == "ban_rates":
                result = await self.get_ban_rates(message.content["patch"])
                await self.send_response(message, result)

    async def get_win_rates(self, champions, patch):
        cache_key = f"wr_{patch}_{','.join(champions)}"
        if cache_key in self.cache:
            return self.cache[cache_key]

        # Query MCP server
        result = await self.mcp_clients["riot_api"].query({
            "type": "win_rates",
            "champions": champions,
            "patch": patch
        })

        self.cache[cache_key] = result
        return result
```

**Knowledge Agent:**

```python
class KnowledgeAgent(BaseAgent):
    def __init__(self):
        super().__init__("knowledge_agent")
        self.rag_client = RAGClient("champion_knowledge_db")
        self.vector_store = VectorStore()

    async def handle_message(self, message):
        if message.message_type == "query":
            query_type = message.content.get("query_type")

            if query_type == "matchups":
                result = await self.get_matchups(
                    message.content["champion"]
                )
                await self.send_response(message, result)

            elif query_type == "synergies":
                result = await self.get_synergies(
                    message.content["champions"]
                )
                await self.send_response(message, result)

    async def get_matchups(self, champion):
        # Query RAG system
        query = f"What champions counter {champion}? What are {champion}'s good matchups?"
        results = await self.rag_client.semantic_search(query, top_k=5)

        # Parse and structure results
        return {
            "counters": results["counters"],
            "favorable": results["favorable"],
            "skill_matchups": results["skill_based"]
        }
```

**Meta Analysis Agent (Iteration 4):**

```python
class MetaAnalysisAgent(BaseAgent):
    def __init__(self):
        super().__init__("meta_analysis_agent")
        self.statistics_agent = "statistics_agent"
        self.knowledge_agent = "knowledge_agent"

    async def handle_message(self, message):
        if message.message_type == "query":
            query_type = message.content.get("query_type")

            if query_type == "predict_pick":
                result = await self.predict_enemy_pick(
                    message.content["draft_state"]
                )
                await self.send_response(message, result)

            elif query_type == "analyze_draft":
                result = await self.analyze_complete_draft(
                    message.content["blue_team"],
                    message.content["red_team"]
                )
                await self.send_response(message, result)

    async def predict_enemy_pick(self, draft_state):
        # Query statistics agent for meta picks
        corr_id = await self.send_message(
            self.statistics_agent,
            "query",
            {"query_type": "meta_picks", "role": draft_state["next_role"]}
        )
        meta_picks = await self.wait_for_response(corr_id)

        # Analyze team composition needs
        # Return prediction with probability
        return {
            "predicted_champion": "Azir",
            "probability": 0.68,
            "alternatives": ["Orianna", "Syndra"]
        }
```

### Strands Agent Configuration

```python
# Pseudo-code structure
class DraftOrchestrator:
    def __init__(self):
        self.draft_state = DraftState()
        self.role_agents = {
            'top': TopLaneAgent(),
            'jungle': JungleAgent(),
            'mid': MidLaneAgent(),
            'bottom': BottomAgent(),
            'support': SupportAgent()
        }
        self.CONFIDENCE_LOCK_THRESHOLD = 0.85
        self.SAFETY_LOCK_TIME = 28  # seconds

    def manage_draft(self):
        # Control draft flow
        # Signal agents when it's their turn
        # Enforce timing constraints
        # Validate selections

class RoleAgent:
    def __init__(self, role: str):
        self.role = role
        self.current_selection = None
        self.confidence_score = 0.0

    async def make_pick(self, draft_state, time_limit=30):
        start_time = time.time()

        # Phase 1: Quick initial selection (safety net)
        initial_pick = await self.quick_analysis(draft_state)
        self.update_selection(initial_pick.champion, initial_pick.confidence)

        # Phase 2: Iterative refinement
        while (time.time() - start_time) < (time_limit - 2):
            # Deep analysis iteration
            refined_pick = await self.deep_analysis(
                draft_state,
                self.current_selection
            )

            # Update if confidence improved
            if refined_pick.confidence > self.confidence_score:
                self.update_selection(
                    refined_pick.champion,
                    refined_pick.confidence
                )

            # Lock if high confidence reached
            if self.confidence_score >= 0.85:
                return self.lock_selection()

            await asyncio.sleep(3)  # Time between iterations

        # Phase 3: Timeout protection
        return self.lock_selection()

    def update_selection(self, champion, confidence):
        """Update hover selection without locking"""
        self.current_selection = champion
        self.confidence_score = confidence
        self.orchestrator.update_hover(self.role, champion, confidence)

    def lock_selection(self):
        """Lock in the current selection"""
        return {
            'champion': self.current_selection,
            'confidence': self.confidence_score,
            'locked': True
        }

    async def quick_analysis(self, draft_state):
        """Fast initial pick - prioritize safety over optimality"""
        # Query RAG for high win-rate, safe blind picks
        # Return champion with 60-70% confidence
        pass

    async def deep_analysis(self, draft_state, current_pick):
        """Thorough analysis considering all factors"""
        # Query RAG for:
        # - Matchup data
        # - Team synergies
        # - Counter-picks
        # - Meta positioning
        # Return champion with updated confidence score
        pass
```

### MCP Integration Points

- **Data Retrieval**: Agents query MCP servers for real-time statistics
- **Context Updates**: RAG continuously updates with latest meta information
- **Historical Analysis**: Access to previous draft patterns and outcomes

### RAG Implementation

- **Vector Database**: Store champion abilities, statistics, and matchup data
- **Semantic Search**: Agents query for relevant strategic information
- **Context Window**: Provide agents with most relevant data for current draft state

## Key Considerations

### Confidence Score Calibration

- **Initial Selection Quality**: First pick must be viable (minimum 60% confidence)
- **Improvement Metrics**: Track how often refinement improves initial pick
- **Threshold Tuning**: Adjust lock threshold based on agent performance
- **Time vs. Quality Trade-off**: Balance analysis depth with available time
- **Fallback Reliability**: Ensure initial selections are always tournament-viable

### Agent Decision Factors for Confidence Scoring

Agents should weight multiple factors when calculating confidence:

**Primary Factors (40-50% weight):**

- Win rate in current patch
- Matchup advantage in lane
- Agent's historical success with champion

**Secondary Factors (30-40% weight):**

- Team composition synergy
- Counter-pick potential against enemy team
- Flexibility/flex pick value

**Tertiary Factors (10-20% weight):**

- Pro play presence and success
- Ban rate (indicating strength/annoyance)
- Learning curve and execution difficulty

**Situational Modifiers:**

- Blind pick vs. counter-pick opportunity (-10% if blind pick risk)
- Early game vs. late game team needs
- Missing damage type in composition (+5-10% if fills gap)
- One-trick potential (+15% if champion is signature pick)

### Timing Management

#### Confidence Score System

A dynamic selection mechanism that allows agents to optimize picks within the 30-second timer while ensuring a valid selection is always made.

**Confidence Thresholds:**

- **High Confidence (≥ 85%)**: Agent locks in champion immediately
- **Medium Confidence (60-84%)**: Champion selected (hover) but agent continues searching
- **Low Confidence (< 60%)**: Keep searching, update selection if better option found

**Workflow Process:**

1. **Initial Selection (0-5s)**: Agent makes rapid first-pass analysis and selects a "safe" champion
   - This ensures a fallback option is always available
   - Selection visible to team but not locked
2. **Iterative Refinement (5-28s)**: Agent continues analysis

   - Queries RAG for deeper strategic insights
   - Evaluates counter-picks and synergies
   - Updates selection if confidence score improves
   - Each iteration produces: `(champion, confidence_score, reasoning)`

3. **Decision Points:**

   - **If confidence ≥ 85%**: Lock immediately, no further searching
   - **If confidence < 85% but improving**: Continue refining until time expires
   - **If 2 seconds remaining**: Lock current selection regardless of confidence

4. **Timeout Protection (28-30s)**: Orchestrator enforces lock
   - At 28s mark, orchestrator signals "final decision"
   - Agent must lock current selection
   - Prevents timeout penalties

**Benefits:**

- Guarantees valid pick even under time pressure
- Optimizes decision quality when time allows
- Balances speed vs. thoroughness
- Prevents draft failures due to indecision

**Example Scenario:**

```
t=0s:  Select "Ornn" (confidence: 65%) - Safe blind pick
t=8s:  Update to "K'Sante" (confidence: 72%) - Better for comp
t=15s: Evaluate "Aatrox" (confidence: 78%) - Counter-pick potential
t=22s: Lock "Aatrox" (confidence: 88%) - High confidence reached
```

**Configuration Parameters:**

- `CONFIDENCE_LOCK_THRESHOLD`: Default 85%
- `SAFETY_LOCK_TIME`: Default 28s (2s buffer)
- `MIN_INITIAL_CONFIDENCE`: Default 60% (for initial selection)
- `ITERATION_INTERVAL`: Default 3-5s between deep analyses

### Strategic Depth

- Agents should consider:
  - Team composition balance (damage types, CC, tankiness)
  - Lane priority and early game power
  - Scaling potential
  - Flex picks and position versatility
  - Objective control (dragon, baron, towers)

### Communication Protocol

- Agents may need to share information about:
  - Intended strategies (early game, scaling, split push)
  - Priority picks they want to secure
  - Champions they can flex to if needed
  - Enemy threats they're concerned about

### Error Handling

- Invalid pick attempts (champion already picked/banned)
- Timeout scenarios
- Agent decision failures
- Data retrieval errors from MCP/RAG

## Potential Enhancements

### Advanced Features

- **Multi-team simulation**: Run multiple draft scenarios simultaneously
- **Meta adaptation**: Agents learn from successful pro play drafts
- **Opponent modeling**: Predict enemy picks based on historical patterns
- **Dynamic strategy**: Agents adjust picks based on emerging team comp

### Data Expansion

- **Stream data integration**: Real-time pro game analysis
- **Player-specific data**: Individual player champion pools and preferences
- **Regional meta differences**: LCK, LPL, LEC, LCS variations
- **Patch prediction**: Anticipate upcoming balance changes

### Evaluation Metrics

- Draft quality scoring
- Win probability accuracy
- Pick/ban efficiency
- Strategic coherence of team compositions

## Notes & Open Questions

### Architecture Decisions

- Should agents communicate directly or only through orchestrator?
- How to handle "flex picks" that can go to multiple roles?
- What level of reasoning should agents expose to users?

### Data Challenges

- Keeping data sources synchronized and up-to-date
- Handling patch transitions when meta is uncertain
- Balancing pro play vs. solo queue data relevance

### Implementation Details

- Strands agent memory and context management
- Python SDK integration patterns for multi-agent coordination
- MCP server setup for various data sources
- RAG chunking strategy for champion and matchup data

---

## Next Steps

1. Set up Strands agents with python-sdk
2. Design MCP server architecture for data sources
3. Implement RAG system for champion knowledge base
4. Build orchestrator logic for draft state management
5. Create role-specific agent prompts and decision frameworks
6. Test with historical draft data
7. Iterate on agent decision quality and coordination
