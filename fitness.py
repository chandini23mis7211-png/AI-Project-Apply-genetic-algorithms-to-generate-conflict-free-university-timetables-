def fitness_function(timetable):
    penalty = 0

    for i in range(len(timetable)):
        for j in range(i + 1, len(timetable)):

            # Same time slot
            if timetable[i][4] == timetable[j][4]:

                # Same teacher
                if timetable[i][2] == timetable[j][2]:
                    penalty += 1

                # Same room
                if timetable[i][3] == timetable[j][3]:
                    penalty += 1

                # Same class
                if timetable[i][0] == timetable[j][0]:
                    penalty += 1

    return 1 / (1 + penalty)