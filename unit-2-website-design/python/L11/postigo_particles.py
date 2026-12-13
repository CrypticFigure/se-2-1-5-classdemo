"""
Filename:       postigo_particles.py
Coded By:       Sebastian Postigo
Date Submitted: 12/13/26
Objective:      Identify most and least likely particles from dictionary
"""

# Define particle & probability dictionary
particles = {'neutron':0.55, 'proton':0.21,
             'meson':0.03, 'muon':0.07,
             'neutrino':0.14}

# Set up starter value for finding min and max particle probability
min_value_key = list(particles.keys())[0]
max_value_key = list(particles.keys())[0]

# Loops through each particle in the dictionary
for particle in particles:
    if (particles[particle] < particles[min_value_key]):
        min_value_key = particle # If the current particle is less than min, make it new min
    elif (particles[particle] > particles[max_value_key]):
        max_value_key = particle # If the current particle is more than max, make it new max

# Prints most and least likely particles with truncated percents
print(f"Most likely particle: {max_value_key} ({particles[max_value_key] * 100:.0f}%)")
print(f"Least likely particle: {min_value_key} ({particles[min_value_key] * 100:.0f}%)")