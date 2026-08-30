def process_team_scores(scores_list):
    try:
        if not scores_list:
            raise ValueError("Scores list is empty")

        total_score = 0
        passed_members = []

        for score in scores_list:
            total_score += score

            if score >= 50:
                passed_members.append(score)

        average = total_score / len(scores_list)

        return average, passed_members

    except (TypeError, ValueError) as error:
        print(f"Error: {error}")
        return None, []


# Test
sample_scores = [45, 50, 75, 90, 60]

avg, passed = process_team_scores(sample_scores)

print(f"Average: {avg}, Passed: {passed}")
