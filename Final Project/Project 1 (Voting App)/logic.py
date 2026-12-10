
import csv
import os

VOTES_FILE = "votes.csv"

def validate_voter_id(voter_id: str) -> tuple[bool, str]:
    """
    Validates the voter's ID.
    Args:
        voter_id: The ID entered by the voter.
    Returns:
        A tuple containing whether the ID is valid and an error message.
    """
    voter_id = voter_id.strip()

    if not voter_id:
        return False, "Please enter a voter ID."
    if not voter_id.isalnum():
        return False, "Voter ID must contain only letters and numbers."
    return True, ""

def has_voted(voter_id: str) -> bool:
    """
    Checks whether a voter ID has already been used.
    Args:
        voter_id: The ID entered by the voter.
    Returns:
        True if the voter has already voted, otherwise False.
    """
    if not os.path.exists(VOTES_FILE):
        return False

    with open(VOTES_FILE, "r", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            if row and row[0] == voter_id:
                return True
    return False

def record_vote(voter_id: str, candidate: str) -> None:
    """
    Records a voter's selection in the CSV file.
    Args:
        voter_id: The ID of the voter.
        candidate: The game selected by the voter.
    Returns:
        None
    """
    with open(VOTES_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([voter_id, candidate])
"chatgpt did help with getting the return 0,0,0,0 and fixed my csv setup."
def get_results() -> tuple[int, int, int, int]:
    """
    Calculates the votes for each game and the total votes.
    Returns:
        A tuple containing Apex votes, Call of Duty votes,
        Minecraft votes, and total votes.
    """
    apex_votes = 0
    cod_votes = 0
    mine_craft_votes = 0

    if not os.path.exists(VOTES_FILE):
        return 0, 0, 0, 0

    with open(VOTES_FILE, "r", newline="") as file:
        reader = csv.reader(file)

        for row in reader:
            if len(row) < 2:
                continue

            game = row[1]

            if game == "Apex":
                apex_votes += 1
            elif game == "Call of Duty":
                cod_votes += 1
            elif game == "MineCraft":
                mine_craft_votes += 1

    total_votes = apex_votes + cod_votes + mine_craft_votes

    return apex_votes, cod_votes, mine_craft_votes, total_votes

