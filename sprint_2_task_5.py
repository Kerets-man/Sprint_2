class Results():
    def __init__(self,victories,draws,losses):
        self.victories = victories
        self.draws = draws
        self.losses = losses


class Football(Results):

    def number_of_wins(self):
        return f'Футбольных побед: {self.victories}'

    def number_of_draws(self):
        return f'Футбольных ничьих: {self.draws}'

    def number_of_losses(self):
        return f'Футбольных поражений: {self.losses}'


    def total_points(self):
        return f'Общее количество очков: {3*self.victories+1*self.draws}'

class Hockey(Results):

    def number_of_wins(self):
        return f'Хоккейных побед: {self.victories}'

    def number_of_draws(self):
        return f'Хоккейных ничьих: {self.draws}'

    def number_of_losses(self):
        return f'Хоккейных поражений: {self.losses}'


    def total_points(self):
        return f'Общее количество очков: {2*self.victories+1*self.draws}'

football_team = Football(2,2,2)
hockey_team = Hockey(2,2,2)

for team in (football_team, hockey_team):
    team.number_of_wins()
    team.number_of_draws()
    team.number_of_losses()
    team.total_points()

print(football_team.number_of_wins())
print(football_team.number_of_draws())
print(football_team.number_of_losses())
print(football_team.total_points())
print(f'------------------------------- ')
print(hockey_team.number_of_wins())
print(hockey_team.number_of_draws())
print(hockey_team.number_of_losses())
print(hockey_team.total_points())



