#!/usr/bin/python3
"""Prime Game"""


def isWinner(x, nums):
    """Determine the winner of prime game across x rounds."""
    # less that 0 or 0 is not a prime
    if not nums or x <= 0:
        return None

    # find largest n so don't repeat prime checks each round
    max_n = 0
    for idx in range(x):
        if nums[idx] > max_n:
            max_n = nums[idx]

    # build a boolean list (true = prime, false = not prime)
    # less than 1 not prime
    if max_n < 1:
        prime = [False]
    else:
        # + 1 because index starts at 0
        prime = [True] * (max_n + 1)
        # 0 not a prime
        prime[0] = False
        # 1 not a prime
        prime[1] = False

        # start at smallest prime
        num = 2
        # stop once num*num passes max_n
        while num * num <= max_n:
            if prime[num]:
                # start at num*num, multiples of num aren't prime,
                # so mark them false
                multiple = num * num
                while multiple <= max_n:
                    prime[multiple] = False
                    # continue to next mutiple of num up to max_n
                    multiple += num
            # go to next index/number
            num += 1

    maria_wins = 0
    ben_wins = 0

    # loop through each round up to x rounds
    for idx in range(x):
        n = nums[idx]

        # count how many true values exist up to index n
        no_of_primes = 0
        for k in range(n + 1):
            if prime[k]:
                no_of_primes += 1

        # if prime wins = odd maria wins since she goes first
        if no_of_primes % 2 == 1:
            maria_wins += 1
        else:
            ben_wins += 1

    # return winner, or none if tied
    if maria_wins > ben_wins:
        return "Maria"
    if ben_wins > maria_wins:
        return "Ben"
    return None
