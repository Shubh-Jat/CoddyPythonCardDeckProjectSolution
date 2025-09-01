def printCard(kinds, suits):
    suit_symbols = {
        "club": "♣",
        "diamond": "♦",
        "heart": "♥",
        "spade": "♠"
    }

    def get_rank_symbol(kind):
        if 1 <= kind <= 13:
            if kind == 1:
                return "A"
            elif kind == 11:
                return "J"
            elif kind == 12:
                return "Q"
            elif kind == 13:
                return "K"
            else:
                return str(kind)
        else:
            return " "

    # Prepare 9 lines, each will accumulate parts from all cards
    lines = [""] * 9

    for kind, suit in zip(kinds, suits):
        rank = get_rank_symbol(kind)
        symbol = suit_symbols.get(suit, " ")

        # Padding for rank alignment
        left = f"{rank:<2}"    # top-left
        right = f"{rank:>2}"   # bottom-right

        # Build this card's lines
        card_lines = [
            "╔═════════╗",
            f"║{left}       ║",
            "║         ║",
            "║         ║",
            f"║    {symbol}    ║",
            "║         ║",
            "║         ║",
            f"║       {right}║",
            "╚═════════╝"
        ]

        # Add to the combined lines with space between cards
        for i in range(9):
            if lines[i] != "":
                lines[i] += " "
            lines[i] += card_lines[i]

    # Print the full multi-card output
    for line in lines:
        print(line)
