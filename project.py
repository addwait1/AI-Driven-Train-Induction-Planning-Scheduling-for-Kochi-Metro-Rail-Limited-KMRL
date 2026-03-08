import pandas as pd
import numpy as np

class TrainInductionSystem:
    def __init__(self, train_data):
        self.df = pd.DataFrame(train_data)

    def calculate_induction_score(self):
        """
        Calculates a score for each train.
        Higher score = Higher priority for induction (revenue service).
        """
        # 1. Mileage Balancing (Prefer trains with lower mileage)
        self.df['mileage_score'] = 1 - (self.df['current_mileage'] / self.df['current_mileage'].max())

        # 2. Fitness Status (Binary: 1 if fit, 0 if maintenance required)
        self.df['fitness_score'] = self.df['is_fit'].astype(int)

        # 3. Branding Commitment (Prefer trains needing more ad exposure)
        self.df['branding_score'] = self.df['pending_ad_hours'] / self.df['pending_ad_hours'].max()

        # Weighted Total Score
        # Weights: Fitness (Critical), Mileage (Medium), Branding (Lower)
        self.df['total_score'] = (
            (self.df['fitness_score'] * 10.0) +
            (self.df['mileage_score'] * 5.0) +
            (self.df['branding_score'] * 2.0)
        )

        # Penalize if currently in Inspection Bay Line (IBL)
        self.df.loc[self.df['location'] == 'IBL', 'total_score'] = -1

        return self.df.sort_values(by='total_score', ascending=False)

# Sample Fleet Data
fleet_data = {
    'train_id': ['T01', 'T02', 'T03', 'T04', 'T05'],
    'current_mileage': [12000, 15000, 11000, 18000, 12500],
    'is_fit': [True, True, True, False, True],
    'pending_ad_hours': [50, 10, 80, 20, 45],
    'location': ['Stabling', 'Stabling', 'Stabling', 'IBL', 'Stabling']
}

# Run Scheduler
scheduler = TrainInductionSystem(fleet_data)
ranked_list = scheduler.calculate_induction_score()

print("Ranked Induction List for Tomorrow's Service:")
print(ranked_list[['train_id', 'total_score', 'location']])