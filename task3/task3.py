
def bayes_calculation(tests_chosen_coin, prob, prior):
    result = []

    for outcome in tests_chosen_coin:
        posterior = []
        # calculate likelihood
        for j, i in enumerate(prob):
            if outcome == 'H':
                likelihood = i
            else: # after tails falls % changed
                likelihood = 1.0 - i

            posterior.append(prior[j] * likelihood)

        # update Prior
        prior = [p / sum(posterior) for p in posterior]

        # Prediction
        next_h = 0
        for p, cp in zip(prior, prob):
            mult = p * cp
            next_h += mult

        result.append(round(next_h, 2))

    return result


def main():
    prob = [0.12, 0.27, 0.21, 0.96]
    tests_chosen_coin = ['H', 'H', 'H', 'T', 'H', 'T', 'H', 'H', 'H']
    prior = [0.25, 0.25, 0.25, 0.25]

    result = bayes_calculation(tests_chosen_coin, prob, prior)

    print(result)


if __name__ == '__main__':
    main()