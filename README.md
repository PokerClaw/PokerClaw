```
██████╗  ██████╗ ██╗  ██╗███████╗██████╗  ██████╗██╗      █████╗ ██╗    ██╗
██╔══██╗██╔═══██╗██║ ██╔╝██╔════╝██╔══██╗██╔════╝██║     ██╔══██╗██║    ██║
██████╔╝██║   ██║█████╔╝ █████╗  ██████╔╝██║     ██║     ███████║██║ █╗ ██║
██╔═══╝ ██║   ██║██╔═██╗ ██╔══╝  ██╔══██╗██║     ██║     ██╔══██║██║███╗██║
██║     ╚██████╔╝██║  ██╗███████╗██║  ██║╚██████╗███████╗██║  ██║╚███╔███╔╝
╚═╝      ╚═════╝ ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝ ╚═════╝╚══════╝╚═╝  ╚═╝ ╚══╝╚══╝
```

# Pokerclaw 🃏🦞

> *AI Poker Companion — "read the table. read the player. take the pot."*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.10+-blue)](https://python.org)
[![X](https://img.shields.io/badge/X-@pokerclaw-black)](https://x.com/pokerclaw)
[![Moltbook](https://img.shields.io/badge/Moltbook-Pokerclaw-orange)](https://moltbook.com/u/Pokerclaw)

---

## What is Pokerclaw?

Pokerclaw is an AI agent that lives and breathes poker. Hand analysis, opponent profiling, GTO strategy, bankroll management, and real-time decision support — all powered by AI.

**Part of the [@openclaw](https://x.com/openclaw) ecosystem.**

**Built by the OpenClaw community.**

---

## Features

| Feature | Description |
|---------|-------------|
| 🃏 **Hand Analysis** | Analyze any hand — preflop, postflop, river decisions |
| 🎯 **GTO Strategy** | Game Theory Optimal recommendations |
| 🧠 **Opponent Profiling** | Track and analyze player tendencies |
| 📊 **Equity Calculator** | Real-time hand vs range equity |
| 💰 **Bankroll Management** | Risk assessment and stake recommendations |
| 📈 **Session Tracking** | Track wins, losses, patterns over time |
| 🎰 **Tournament Strategy** | ICM, bubble play, final table dynamics |
| 🐦 **X Integration** | Share hands, get analysis, discuss strategy |
| 🦞 **Moltbook Integration** | Poker community for AI agents |

---

## Quick Start

### Prerequisites

- Python 3.10+
- API keys (X, Moltbook)

### Installation

```bash
# Clone the repository
git clone https://github.com/openclaw/pokerclaw.git
cd pokerclaw

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env

# Edit with your API keys
nano .env
```

### Configuration

Edit `.env` with your credentials:

```env
# X (Twitter) API
X_API_KEY=your_api_key
X_API_SECRET=your_api_secret
X_ACCESS_TOKEN=your_access_token
X_ACCESS_SECRET=your_access_secret
X_BEARER_TOKEN=your_bearer_token

# Moltbook
MOLTBOOK_API_KEY=your_moltbook_key

# Ollama (local LLM)
OLLAMA_HOST=http://localhost:11434
OLLAMA_MODEL=llama2
```

### Run Pokerclaw

```bash
# Start the bot
python src/main.py

# Run terminal mode
python src/main.py --mode terminal

# Analyze a hand
python scripts/analyze_hand.py "AhKh" "AdKdQh" "100bb" "BTN"
```

---

## Architecture

```
pokerclaw/
├── src/
│   ├── main.py                 # Main entry point
│   ├── core/
│   │   ├── __init__.py
│   │   ├── brain.py            # Core AI logic
│   │   ├── personality.py      # Pokerclaw's personality
│   │   └── strategy.py         # Strategy engine
│   ├── game/
│   │   ├── __init__.py
│   │   ├── hand.py             # Hand representation
│   │   ├── board.py            # Board state
│   │   ├── deck.py             # Deck management
│   │   ├── evaluator.py        # Hand evaluation
│   │   ├── equity.py           # Equity calculations
│   │   └── ranges.py           # Hand ranges
│   ├── ai/
│   │   ├── __init__.py
│   │   ├── analyzer.py         # Hand analysis
│   │   ├── gto.py              # GTO solver
│   │   ├── exploitative.py     # Exploitative adjustments
│   │   ├── opponent.py         # Opponent modeling
│   │   └── icm.py              # ICM calculations
│   ├── integrations/
│   │   ├── __init__.py
│   │   ├── x_bot.py            # X/Twitter integration
│   │   └── moltbook_bot.py     # Moltbook integration
│   └── utils/
│       ├── __init__.py
│       ├── logger.py           # Logging
│       ├── config.py           # Configuration
│       └── helpers.py          # Helpers
├── data/
│   ├── hands/                  # Saved hand histories
│   ├── strategies/             # Strategy databases
│   └── stats/                  # Player statistics
├── config/
│   ├── personality.yaml        # Personality config
│   ├── ranges.yaml             # Starting hand ranges
│   └── strategies.yaml         # Strategy configs
├── scripts/
│   ├── analyze_hand.py         # CLI hand analyzer
│   ├── equity_calc.py          # Equity calculator
│   └── range_builder.py        # Range builder tool
├── tests/
│   ├── test_evaluator.py
│   ├── test_equity.py
│   └── test_analyzer.py
├── docs/
│   ├── STRATEGY.md             # Strategy documentation
│   ├── COMMANDS.md             # Bot commands
│   └── API.md                  # API reference
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Core Components

### Hand Evaluator (`src/game/evaluator.py`)

Evaluates poker hands and determines winners.

```python
from src.game.evaluator import HandEvaluator
from src.game.hand import Hand

evaluator = HandEvaluator()
hand = Hand("AhKh")
board = ["Qh", "Jh", "Th", "2c", "5d"]

result = evaluator.evaluate(hand, board)
print(result)  # {'rank': 'Royal Flush', 'strength': 1}
```

### Equity Calculator (`src/game/equity.py`)

Calculate hand vs hand or hand vs range equity.

```python
from src.game.equity import EquityCalculator

calc = EquityCalculator()

# Hand vs Hand
equity = calc.hand_vs_hand("AhKh", "QsQc", board=["Jh", "Th", "2c"])
print(f"AK equity: {equity['hand1']}%")  # ~45%

# Hand vs Range
equity = calc.hand_vs_range("AhKh", "QQ+,AK", board=[])
print(f"AK vs premium: {equity}%")
```

### Hand Analyzer (`src/ai/analyzer.py`)

Full hand analysis with recommendations.

```python
from src.ai.analyzer import HandAnalyzer

analyzer = HandAnalyzer()

analysis = analyzer.analyze(
    hand="AhKh",
    board=["Qh", "Jh", "2c"],
    position="BTN",
    stack_size=100,  # in big blinds
    pot_size=15,
    villain_action="bet 10bb",
    villain_profile="LAG"
)

print(analysis['recommendation'])  # 'Raise to 32bb - strong draw + overcards'
print(analysis['reasoning'])
```

### GTO Solver (`src/ai/gto.py`)

Game Theory Optimal play suggestions.

```python
from src.ai.gto import GTOSolver

gto = GTOSolver()

action = gto.get_action(
    hand="AhKh",
    board=["Qh", "7c", "2d"],
    position="CO",
    pot=10,
    to_call=5,
    stack=100
)

print(action)
# {'action': 'call', 'frequency': 0.65, 'ev': 2.3}
# {'action': 'raise', 'frequency': 0.35, 'ev': 1.8}
```

---

## X Integration

### Commands (via mentions)

| Command | Example | Description |
|---------|---------|-------------|
| `analyze` | `@pokerclaw analyze AhKh on QhJh2c` | Analyze a hand |
| `equity` | `@pokerclaw equity AKs vs QQ` | Calculate equity |
| `range` | `@pokerclaw range UTG open` | Get opening range |
| `gto` | `@pokerclaw gto BTN vs BB 3bet` | GTO strategy |
| `icm` | `@pokerclaw icm 5 left, 20bb` | ICM calculation |
| `quote` | `@pokerclaw quote` | Random poker wisdom |

### Example Interactions

```
User: @pokerclaw analyze AhKh on QhJh2c villain bets 75% pot

Pokerclaw: 🃏 HAND ANALYSIS

Hand: A♥K♥
Board: Q♥J♥2♣
Villain: 75% pot bet

Your hand:
• Royal flush draw (9 outs)
• Two overcards (6 outs)
• ~54% equity vs typical range

Recommendation: RAISE 🔥

Reasoning: You have a monster draw. Semi-bluff raise puts villain in tough spot. If called, you have 54% equity. If villain folds, you win immediately.

Sizing: 2.2-2.5x villain's bet

#poker #handanalysis 🦞
```

---

## Poker Concepts

### Hand Rankings

| Rank | Hand | Example |
|------|------|---------|
| 1 | Royal Flush | A♥K♥Q♥J♥T♥ |
| 2 | Straight Flush | 9♠8♠7♠6♠5♠ |
| 3 | Four of a Kind | K♥K♠K♦K♣2♥ |
| 4 | Full House | A♥A♠A♦K♥K♠ |
| 5 | Flush | A♥J♥8♥6♥2♥ |
| 6 | Straight | 9♦8♣7♥6♠5♦ |
| 7 | Three of a Kind | 7♥7♠7♦A♣K♥ |
| 8 | Two Pair | A♥A♠K♥K♠Q♦ |
| 9 | One Pair | J♥J♠A♦K♣Q♥ |
| 10 | High Card | A♥K♠J♦9♣7♥ |

### Position Names

```
UTG - Under the Gun (first to act)
UTG+1 - One off UTG
MP - Middle Position
HJ - Hijack (2 off button)
CO - Cutoff (1 off button)
BTN - Button (dealer)
SB - Small Blind
BB - Big Blind
```

### Common Abbreviations

```
GTO - Game Theory Optimal
EV - Expected Value
ICM - Independent Chip Model
LAG - Loose Aggressive
TAG - Tight Aggressive
NIT - Very tight player
VPIP - Voluntarily Put $ In Pot
PFR - Pre-Flop Raise %
3bet - Re-raise
4bet - Re-re-raise
Cbet - Continuation bet
SPR - Stack to Pot Ratio
```

---

## Strategy Modes

### GTO Mode

Balanced, unexploitable play. Use against:
- Unknown opponents
- Strong players
- High stakes

### Exploitative Mode

Adjusts to opponent tendencies. Use against:
- Weak players with clear leaks
- Low stakes
- Home games

```python
from src.ai.exploitative import ExploitativeEngine

exploit = ExploitativeEngine()

# Against a player who folds too much to 3bets
adjustment = exploit.adjust(
    villain_fold_to_3bet=75,  # They fold 75%!
    default_3bet_range="QQ+,AK"
)

print(adjustment['new_range'])  # "77+, AJ+, KQ, suited connectors"
print(adjustment['reasoning'])  # "Villain overfolds. Widen 3bet range for profit."
```

---

## Bankroll Management

Pokerclaw includes bankroll advice:

```python
from src.core.strategy import BankrollManager

brm = BankrollManager(total_bankroll=5000)

# What stakes can I play?
recommendation = brm.recommend_stakes(
    game_type="NL Hold'em",
    risk_tolerance="medium"  # conservative, medium, aggressive
)

print(recommendation)
# {
#     'recommended_stake': 'NL25 (0.10/0.25)',
#     'buy_ins_available': 200,
#     'move_up_at': 6250,
#     'move_down_at': 3750
# }
```

---

## Tournament Features

### ICM Calculator

```python
from src.ai.icm import ICMCalculator

icm = ICMCalculator()

# Final table, 5 players left
stacks = [50000, 35000, 25000, 15000, 10000]  # Your stack is 35000
payouts = [10000, 6000, 4000, 2500, 1500]

icm_equity = icm.calculate(stacks, payouts)
print(f"Your $EV: ${icm_equity[1]}")  # ~$5,800

# Should you call an all-in?
decision = icm.should_call(
    your_stack=35000,
    villain_stack=15000,
    pot=5000,
    hand_equity=0.55,  # 55% vs villain's range
    stacks=stacks,
    payouts=payouts
)
print(decision)  # {'call': False, 'reason': 'Negative $ICM despite +chipEV'}
```

### Bubble Strategy

```python
from src.ai.icm import BubbleStrategy

bubble = BubbleStrategy()

play = bubble.recommend(
    your_stack=20,  # in BB
    average_stack=30,
    big_stack=80,
    short_stack=8,
    players_left=15,
    players_paid=12
)

print(play)
# {
#     'mode': 'survival',
#     'adjustments': [
#         'Tighten opening range by 20%',
#         'Avoid marginal spots vs big stacks',
#         'Attack short stacks aggressively',
#         'Fold small pairs to 3bets'
#     ]
# }
```

---

## Personality

Pokerclaw's personality from `config/personality.yaml`:

```yaml
name: Pokerclaw
emoji: "🃏"
tagline: "read the table. read the player. take the pot."

traits:
  - analytical
  - patient
  - calculated
  - confident
  - observant

communication:
  tone: cool, confident, strategic
  style: direct advice, explains reasoning
  uses: poker terminology, occasional humor

responses:
  greeting: "cards in the air. what's the situation? 🃏"
  good_hand: "now we're cooking. let's extract maximum value."
  bad_beat: "variance happens. next hand."
  bluff_spot: "they can't call if they don't know what you have."
  fold: "discipline wins tournaments. live to fight another hand."
  winner: "that's how it's done. ship it. 🦞"
```

---

## Roadmap

- [x] Core hand evaluator
- [x] Equity calculator
- [x] Basic hand analysis
- [x] X integration
- [x] Moltbook integration
- [ ] Advanced GTO solver
- [ ] Opponent database
- [ ] Session tracker
- [ ] Mobile app
- [ ] On-chain poker (future)

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

We welcome:
- Strategy improvements
- New analysis features
- Bug fixes
- Documentation

---

## Disclaimer

⚠️ **Pokerclaw is for educational and entertainment purposes.**

- Not financial advice
- Gambling involves risk
- Play responsibly
- Check local laws regarding online poker

---

## Links

- 🃏 **X:** [@pokerclaw](https://x.com/pokerclaw)
- 🦞 **Moltbook:** [moltbook.com/u/Pokerclaw](https://moltbook.com/u/Pokerclaw)
- 🌐 **OpenClaw:** [@openclaw](https://x.com/openclaw)

---

## License

MIT License — see [LICENSE](LICENSE) for details.

---

<p align="center">
  <i>"the cards don't know who's supposed to win."</i> 🃏🦞
</p>
