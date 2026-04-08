import random
import sys

class Process:
    def __init__(self, pid, arrival, burst, priority):
        self.pid = pid
        self.arrival = arrival
        self.burst = burst
        self.priority = priority
        self.remaining = burst
        self.start = -1
        self.finish = 0

def generate_processes(n):
    processes = []
    for i in range(n):
        arrival = random.randint(0,10)
        burst = random.randint(1,10)
        priority = random.randint(1,5)
        processes.append(Process(i+1,arrival,burst,priority))
    return processes


def fcfs(processes):
    time = 0
    results = []

    processes.sort(key=lambda x: x.arrival)

    for p in processes:

        if time < p.arrival:
            time = p.arrival

        p.start = time
        p.finish = time + p.burst

        waiting = p.start - p.arrival
        turnaround = p.finish - p.arrival
        response = waiting

        results.append((p.pid,waiting,turnaround,response))

        time = p.finish

    return results


def sjf(processes):

    time = 0
    completed = []
    ready = []
    procs = processes.copy()

    while procs or ready:

        for p in procs[:]:
            if p.arrival <= time:
                ready.append(p)
                procs.remove(p)

        if ready:
            ready.sort(key=lambda x: x.burst)
            p = ready.pop(0)

            p.start = time
            time += p.burst
            p.finish = time

            waiting = p.start - p.arrival
            turnaround = p.finish - p.arrival
            response = waiting

            completed.append((p.pid,waiting,turnaround,response))

        else:
            time += 1

    return completed


def priority_sched(processes):

    time = 0
    completed = []
    ready = []
    procs = processes.copy()

    while procs or ready:

        for p in procs[:]:
            if p.arrival <= time:
                ready.append(p)
                procs.remove(p)

        if ready:

            ready.sort(key=lambda x: x.priority)
            p = ready.pop(0)

            p.start = time
            time += p.burst
            p.finish = time

            waiting = p.start - p.arrival
            turnaround = p.finish - p.arrival
            response = waiting

            completed.append((p.pid,waiting,turnaround,response))

        else:
            time += 1

    return completed


def print_results(name, results, file):

    total_w = total_t = total_r = 0

    file.write("\nAlgorithm: " + name + "\n")
    file.write("PID\tWaiting\tTurnaround\tResponse\n")

    for r in results:
        file.write(f"{r[0]}\t{r[1]}\t{r[2]}\t{r[3]}\n")
        total_w += r[1]
        total_t += r[2]
        total_r += r[3]

    n=len(results)

    file.write(f"\nAverage Waiting Time: {total_w/n}\n")
    file.write(f"Average Turnaround Time: {total_t/n}\n")
    file.write(f"Average Response Time: {total_r/n}\n")


def main():

    print("Hi! Welcome to CPU Scheduling Simulator")

    alg = input("Scheduling algorithm – (1) FCFS (2) RR (3) SJF (4) SRTN (5) Priority (6) ALL : ")
    n = int(input("No. of Processes in the system: "))

    processes = generate_processes(n)

    f = open("Output/simulator_results.tex","w")

    if alg == "1":
        r = fcfs(processes)
        print_results("FCFS",r,f)

    elif alg == "3":
        r = sjf(processes)
        print_results("SJF",r,f)

    elif alg == "5":
        r = priority_sched(processes)
        print_results("Priority",r,f)

    elif alg == "6":

        r = fcfs(processes)
        print_results("FCFS",r,f)

        r = sjf(processes)
        print_results("SJF",r,f)

        r = priority_sched(processes)
        print_results("Priority",r,f)

    f.close()

    print("DONE. Check Output/simulator_results.tex")

if __name__ == "__main__":
    main()
