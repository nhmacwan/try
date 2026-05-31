import networkx as nx
import cvxpy as cp
import random
import numpy as np

# # Get the weight values
# def get_topology_matrix(N ,s, t):
#     # Generate random edges for the graph
# #     edges = random.sample(range(1, N+1), N)
# #     s = edges
# #     t = edges[1:] + [edges[0]]  # Ensure the last node points to the first node
    
    
#     # Create a directed graph
#     G = nx.DiGraph()
#     G.add_edges_from(zip(s, t))

#     # Forming the adjacency matrix
#     A = nx.adjacency_matrix(G).todense()
#     A = np.array(A) 
#     A_full = np.logical_or(A.T, A).astype(int)
    

#     # Initialize the matrix W_array for each agent
#     W_array = np.zeros((N, N, N, N))

#     for i in range(N):
#         for j in range(N):
#             e_i = np.zeros(N)
#             e_j = np.zeros(N)
#             e_i[i] = 1
#             e_j[j] = 1
#             W_array[:, :, i, j] = np.eye(N) - np.outer(e_i - e_j, e_i - e_j) / 2

#     q = cp.Variable()
#     # Initialize W_neighbor with the correct dimensions
#     W_neighbor = cp.Variable((N, N))
#     W = cp.Variable((N, N), symmetric=True)

#     constraints = [W_neighbor >= 0]

#     constraints += [cp.sum(1 - cp.multiply(A_full, W_neighbor)) == 0]  # Use cp.multiply for element-wise multiplication

#     weighted_sum = 0
#     for i in range(N):
#         for j in range(N):
#             weighted_sum += W_neighbor[i, j] * W_array[:, :, i, j]

#     # Define the semidefinite constraint using cp.Variable
#     SDP_var = cp.Variable((N, N), symmetric=True)
#     constraints += [SDP_var >> np.eye(N)]  # Here, we specify that SDP_var is positive semidefinite

#     constraints += [W == SDP_var - 1/N * np.eye(N) - q * np.eye(N)]
#     constraints += [cp.sum(W, axis=1) == 1]

#     objective = cp.Minimize(q)
#     problem = cp.Problem(objective, constraints)
#     problem.solve()

#     return W.value, q.value, A_full

# # Example usage with N=10
# # N = 10
# # W, q = get_topology_matrix(N)

# # N = 4
# # s = [1, 1, 2, 3]
# # t = [2, 4, 3, 4]
# # G = nx.DiGraph()
# # G.add_edges_from(zip(s, t))

# # # Call the function
# # W, q = get_topology_matrix(G, N)

# def select_random_neighbor(adjacency_matrix):
#     num_agents = adjacency_matrix.shape[0]

#     # Choose a random agent
#     random_agent = np.random.randint(num_agents)

#     # Find the neighbors of the random agent
#     neighbors = np.nonzero(adjacency_matrix[random_agent])[0]

#     if len(neighbors) == 0:
#         # If the random agent has no neighbors, return None
#         return None, None

#     # Choose a random neighbor from the list of neighbors
#     random_neighbor = np.random.choice(neighbors)

#     return random_agent, random_neighbor


# def select_random_neighbor_multi(adjacency_matrix, agent_idx):
#     num_agents = adjacency_matrix.shape[0]

#     # Choose a random agent
#     random_agent = agent_idx

#     # Find the neighbors of the random agent
#     neighbors = np.nonzero(adjacency_matrix[random_agent])[0]

#     if len(neighbors) == 0:
#         # If the random agent has no neighbors, return None
#         return None, None

#     # Choose a random neighbor from the list of neighbors
#     random_neighbor = np.random.choice(neighbors)

#     return random_neighbor

# def create_digraph_nodes_edge(N):

#     # Create a list of unique values (nodes)
#     nodes = list(range(1, N + 1))

#     # Shuffle the nodes randomly
#     random.shuffle(nodes)

#     # Repeat the shuffled nodes to create vectors s and t
#     s = nodes + nodes
#     t = random.sample(nodes, len(nodes)) + random.sample(nodes, len(nodes))
    
#     return s, t


# agents_num=4
# s, t = create_digraph_nodes_edge(agents_num)
    
# adjacency_matrix, lambda_2, a_full = get_topology_matrix(agents_num, s ,t)

# # DO the necessary import
# import numpy as np
# from numpy import float64 as realN
# from numba import jit
# from numba.typed import Dict
# import matplotlib
# import matplotlib.pyplot as plt


# # Import our Interval module and related arithmetic operations
# from DaTaReachControl.interval import *

# # Import the ODE solver functions
# from DaTaReachControl import generateTraj, synthNextState, synthTraj, synthTraj_multi

# ##### Define the Unicycle system dynamics and the initial trajectory is generated ###
# #####################################################################################

# # Define a seed for reproductibility
# np.random.seed(2339) # 2339 3626 923 sexy traj: (3963 c_vmax =  1.0 c_wmax =  1.5 c_rot = 5)

# # Sampling time -> Delta t
# sampling_time = 0.1

# # agents_num=4
# # Define the initial state
# initial_state = np.array([-2, -2.5, np.pi/2])
# # print(initial_state)
# # initial_states = [np.array([-np.random.uniform(2), -np.random.uniform(3), np.pi/2], dtype=np.float64) for _ in range(agents_num)]
# initial_states = [np.array([-2, -2.5, np.pi/2])*np.random.uniform(0,0.1) for _ in range(agents_num)]

# # print('initial state', initial_states[0])


# # Number of data point in random trajectory
# n_data_max = 15

# # Input bounds \mathcal{U}
# # v_max_list = [np.random.uniform(4) for _ in range(agents_num)]
# v_max_list = [3 for _ in range(agents_num)]

# # w_max_list = [np.random.uniform(1) * (2*np.pi) for _ in range(agents_num)]
# w_max_list = [0.5* (2*np.pi) for _ in range(agents_num)]


# v_min_list = [-1*item for item in v_max_list]
# w_min_list = [-1*item for item in w_max_list]

# # print('v lists are', v_max_list, v_min_list)
# input_lb_list = [np.array([v_min_list[item], w_min_list[item]], dtype=np.float64) for item in range(agents_num)]
# input_ub_list = [np.array([v_max_list[item], w_max_list[item]], dtype=np.float64) for item in range(agents_num)]

# # print('input is',input_lb_list[0])


# # Generate random input sequence
# v_seq_in = -1 *(np.random.rand(n_data_max,1) - 0)
# w_seq_in = 2 * (np.random.rand(n_data_max,1) - 0.5)

# v_seq_list = [( v_seq_in* v_max_list[_]) for _ in range(agents_num)] 
# # v_seq_list[1] = v_seq_list[0]
# w_seq_list = [(w_seq_in * w_max_list[_]) for _ in range(agents_num)]
# # w_seq_list=  [[0.06589526, -0.85217661, 2.54606606,-1.98591109, 1.6745822,-2.87754022,-2.45932151,2.91760841,0.27365117,-2.81536022,1.03716111,2.88826114,2.34539424,1.85445015 ,-0.73448513] for _ in range(agents_num)]
# # w_int = np.load('test.npy')
# # w_seq_list = [w_int for i in range(agents_num)]
    
# # print('vseq is', v_seq_list[0])
# # print('wseq is', w_seq_list[0])
# # We ensure sufficient excitations in all control directions to have a 'rich' trajectory
# # Number of data points used while applying such excitations
# nSep = int(n_data_max /2)



# # Basically randomly pick data point in the trajectory with v = w  = 0, v=0 and w = random, w =0 and v = random 
# sep_index_int = np.random.choice([ i for i in range(n_data_max)], nSep, replace=False)
# sepIndexes = [sep_index_int for _ in range(agents_num)]
# # print(sepIndexes)


        

# def traj_set_val(w_seq, v_seq, sepIndexes):
# #     print('in fun wseq', w_seq)
#     for i in range(1,nSep):
#         zero_or_no = np.random.choice([0,1], p=[0.2,0.8])
#         if zero_or_no == 0:
#             w_seq[sepIndexes[i],0] = 0
#             v_seq[sepIndexes[i],0] = 0
#             continue
#         v_or_theta = np.random.choice([0,1], p=[0.4,0.6])
#         if v_or_theta == 0: # pick v
#             w_seq[sepIndexes[i],0] = 0
#         else: # pick theta
#             v_seq[sepIndexes[i],0] = 0

#     return w_seq, v_seq

# # for agent in range(agents_num):
# for agent in range(agents_num):
    
#     if agent == 0:
#         w_seq_list[agent], v_seq_list[agent] = traj_set_val(w_seq_list[agent], v_seq_list[agent], sepIndexes[agent])
#     else:
# #         w_seq_list[agent], v_seq_list[agent] = w_seq_list[0]*np.random.uniform(0.1, 1), v_seq_list[0]*np.random.uniform(0.1, 1)
#         w_seq_list[agent], v_seq_list[agent] = w_seq_list[0], v_seq_list[0]
        
# # print('w_seq after traj set', w_seq_list[0])
        
# # Randomly generated control sequence.
# rand_control = [np.hstack((v_seq_list[_],w_seq_list[_])) for _ in range(agents_num)]  
# # print ('Random control applied at each time step: ')
# print('the length of rand conrtol is', len(rand_control))
# # print(rand_control[0])
# # rand_control[1] = rand_control[0]

# # Input signal to evaluate a trajectory of the system
# c_vmax_list =  [1.0 for _ in range(agents_num)] 
# c_wmax_list =  [1. for _ in range(agents_num)]
# c_rot = [6 for _ in range(agents_num)]
# t_end = (n_data_max-1) * sampling_time

# # Build a function to output the corresponding control value at a given time t \in [0, 4]
# # t \in [0, 1.5] corresponds to the trajectory T_15
# # @jit(nopython=True, parallel=False, fastmath=True)
# def agent_uOver(t_lb, t_ub, rand_control, c_vmax, c_wmax, c_rot, t_end):
#     x_lb = np.empty(2, dtype=realN)
#     x_ub = np.empty(2, dtype=realN)
# #     print('t_lb is', t_lb)
# #     print('t_ub is', t_ub)
    
#     if t_lb < t_end + (1.0 * sampling_time) - 1e-6:
#         indx = int(t_lb / sampling_time)
#         x_lb[:] = rand_control[indx, :]
#         x_ub[:] = rand_control[indx, :]
#         return x_lb, x_ub
#     x_lb[0] = c_vmax
#     x_ub[0] = c_vmax
#     x_lb[1], x_ub[1] = cos_i(c_rot * (t_lb - t_end), c_rot * (t_ub - t_end))
#     x_lb[1], x_ub[1] = mul_i_scalar(x_lb[1], x_ub[1], c_wmax)
# #     print('x_lb is', x_lb)
# #     print('x_ub is', x_ub)
    
#     return x_lb, x_ub

# #     return x_lb, x_ub

# # Unknown dynamics of the unicycle
# def fFun(x):
#     return np.zeros(3, dtype=np.float64)
# def GFun(x):
#     return np.array([[np.cos(x[2]), 0], [np.sin(x[2]), 0], [0.0, 1.0]])

# # Temporary function used by the ODE solver
# def uFun(t, agent_index, rand_control, c_vmax_list, c_wmax_list, c_rot, t_end):
# #     print('t is', t)
#     u_t, _ = agent_uOver(t, t, rand_control[agent_index], c_vmax_list[agent_index], c_wmax_list[agent_index], c_rot[agent_index], t_end)
# #     print('u_t is',u_t)
#     return u_t.reshape(-1, 1)


# nPoint = 81  # Precise the trajectory length (including T_15)
# dt = 0.05  # Delta time of the computed trajectory

# # Create the time tables
# tVal_1 = np.array([i * dt for i in range(nPoint + 1)])
# tMeas = np.array([i * sampling_time for i in range(n_data_max)])

# traj_list = []  # Store the trajectories for each agent

# for agent_index in range(agents_num):
# #     random_agent, random_neighbor = select_random_neighbor(a_full) # All agents need to communicate once at least
    

#     tVal_1, traj, trajDot = synthTraj(fFun, GFun, lambda t: uFun(t, agent_index, rand_control, c_vmax_list, c_wmax_list, c_rot, t_end), initial_states[agent_index], tVal_1, atol=1e-10, rtol=1e-10)
# #     tVal_1, traj, trajDot = synthTraj_multi2(fFun, GFun,
# #                                       lambda t: uFun(t, agent_index,
# #                                                      rand_control,
# #                                                      c_vmax_list,
# #                                                      c_wmax_list, c_rot, t_end),
# #                                       initial_states, tVal_1, a_full,
# #                                       agent_index,
# #                                       atol=1e-10, rtol=1e-10)
    
#     tVal = tVal_1[:-1]
#     traj_list.append((tVal, traj))

# # @jit(nopython=True, parallel=False, fastmath=True)
# def agent_generate_trajectory(agent_index, nPoint, tVal, traj, trajDot, rand_control, sampling_time, dt):
#     u_values = np.empty((nPoint, rand_control[agent_index].shape[1]), dtype=np.float64)
#     for i in range(u_values.shape[0]):
#         t_lb, t_ub = agent_uOver(tVal[i], tVal[i], rand_control[agent_index], c_vmax_list[agent_index], c_wmax_list[agent_index], c_rot[agent_index], t_end)
# #         print('t_lb is', t_lb)
# #         print('t_ub is', t_ub)
        
#         u_values[i, :] = t_lb

#     # Construct the state evolution and the state derivative evolution
#     x_values = traj[:, :]
#     xdot_values = trajDot[:-1, :]

#     # Generate the trajectory corresponding to random input sequence
#     rand_init_traj_vec = np.zeros((n_data_max + 1, initial_states[agent_index].size), dtype=np.float64)
#     rand_init_traj_der_vec = np.zeros((n_data_max, initial_states[agent_index].size), dtype=np.float64)
#     rand_init_input_vec = np.zeros((n_data_max, rand_control[agent_index].shape[1]), dtype=np.float64)
#     repeat_val = int(sampling_time / dt)
#     for i in range(0, repeat_val * rand_control[agent_index].shape[0], repeat_val):
#         rand_init_input_vec[int(i / repeat_val), :] = u_values[i, :]
#         rand_init_traj_der_vec[int(i / repeat_val), :] = xdot_values[i, :]
#         rand_init_traj_vec[int(i / repeat_val), :] = x_values[i, :]
#     rand_init_traj_vec[-1, :] = x_values[repeat_val * rand_control[agent_index].shape[0], :]

#     return rand_init_traj_vec, rand_init_traj_der_vec, rand_init_input_vec, x_values, xdot_values, u_values, t_lb, t_ub


# # Generate trajectories for each agent
# agent_traj_list = []
# for agent_index in range(agents_num):
#     agent_traj_vec, agent_traj_der_vec, agent_input_vec, x_val, xdot_val, u_values_vec, t_l_b, t_u_b = agent_generate_trajectory(agent_index, nPoint, tVal, traj_list[agent_index][1], trajDot, rand_control, sampling_time, dt)
#     agent_traj_list.append((agent_traj_vec, agent_traj_der_vec, agent_input_vec, x_val, xdot_val, u_values_vec, t_l_b, t_u_b))



# # fOver and Gover compute the over-approximations \mathrm{f} and \mathrm{G} defined in the differential inclusion
# from DaTaReachControl import initOverApprox, fover, Gover

# # Custom type that helps to provide the side information
# from DaTaReachControl import depTypeF, depTypeG, depTypeGradF, depTypeGradG
# from DaTaReachControl import depTypebf, depTypebG


# ########### Build the over-approximations of f and G ##########

# # Lipschitz constants from side information 1.
# Lf = [np.array([0.01, 0.01, 0.01], dtype=realN) for _ in range(agents_num)] # Upper bound on the Lipschitz constant of f
# LG = [np.array([[1.1,0],[1.1,0],[0,0.01]], dtype=realN) for _ in range(agents_num)]# Upper bound on the Lipschitz constant of G

# def side_info(dep_Type_F, dep_type_G):
#     # Side information 2. -> Vector field is independent of the position
#     nDepf = Dict(*dep_Type_F)
#     nDepf[0] = np.array([0,1], dtype=np.int64)
#     nDepf[1] = np.array([0,1], dtype=np.int64)
#     nDepf[2] = np.array([0,1], dtype=np.int64)

#     # Side information 2. -> Vector field is independent of the position
#     nDepG = Dict(*dep_type_G)
#     nDepG[(0,0)] = np.array([0,1],dtype=np.int64)
#     nDepG[(1,0)] = np.array([0,1],dtype=np.int64)
#     nDepG[(2,1)] = np.array([0,1],dtype=np.int64)

#     return nDepf, nDepG

# nDepF_list = []
# nDepG_list = []


# for i in range(agents_num):
#     mid_F, mid_G = side_info(depTypeF, depTypeG)
#     nDepF_list.append(mid_F)
#     nDepG_list.append(mid_G)
    


# # Encode the knowledge that G_{1,2} and G_{2,1} are both zeros (side information 1.). This does not need to be set as the value zero for their
# # Lipschitz constants will help to obtain them on the fly
# @jit(nopython=True)
# def knownGfun(x_lb, x_ub, uknown=None):
#     res_lb = np.zeros((3,2),dtype=realN)
#     res_ub = np.zeros((3,2),dtype=realN)
#     return res_lb, res_ub

# over_approx_list = []
# for agent_ind in range(agents_num):

#     # Create a structure that store the information needed to over-approximate f and G
#     overApprox = initOverApprox(
#         Lf[agent_ind],
#         LG[agent_ind],
#         Lfknown=None,
#         LGknown=None,
#         nvDepF=nDepF_list[agent_ind],
#         nvDepG=nDepG_list[agent_ind],
#         bf=depTypebf, 
#         bG =depTypebG ,
#         bGf = depTypeGradF,
#         bGG=depTypeGradG,
#         xTraj=agent_traj_list[agent_ind][0],
#         xDotTraj=agent_traj_list[agent_ind][1], 
#         uTraj=agent_traj_list[agent_ind][2],
#         useGronwall=False, verbose=False, Gknown=knownGfun)
#     over_approx_list.append(overApprox)


# # The first iteration is slow because of numba not caching the functions
# # Compute over-approximation at each point in x_values


# xdot_lb_list = [np.zeros((nPoint, agent_traj_list[agent_idx][3].shape[1])) for agent_idx in range(agents_num)]
# xdot_ub_list = [np.zeros((nPoint, agent_traj_list[agent_idx][3].shape[1])) for agent_idx in range(agents_num)]

# # xdot_ub = np.zeros((nPoint, x_values.shape[1]))
# f_lb_list = []
# f_ub_list = []
# for agent_idx in range(agents_num):
# #     f_lb_mid = []
# #     f_ub_mid = []
# #     print('agent is', agent_idx)
# #     xdot_lb_list = [np.zeros((nPoint, agent_traj_list[agent_idx][3].shape[1])) for agent_idx in range(agents_num)]
# #     xdot_ub_list = [np.zeros((nPoint, agent_traj_list[agent_idx][3].shape[1])) for agent_idx in range(agents_num)]
#     for point in range(nPoint):
#         f_lb, f_ub = fover(over_approx_list[agent_idx], 
#                            agent_traj_list[agent_idx][3][point,:],
#                            agent_traj_list[agent_idx][3][point,:])
# #         print(f_lb)
#         G_lb, G_ub = Gover(over_approx_list[agent_idx], agent_traj_list[agent_idx][3][point,:], agent_traj_list[agent_idx][3][point,:], knownG=knownGfun)
#         xdot_lb_list[agent_idx][point,:], xdot_ub_list[agent_idx][point,:] = add_i(f_lb, f_ub, *mul_Ms_i(G_lb, G_ub, agent_traj_list[agent_idx][5][point,:]))
    
#     f_lb_list.append(f_lb)
#     f_ub_list.append(f_ub)


# # Lipschitz constants from side information 1.
# Lf_ca = [np.array([0.0, 0.0, 0.0], dtype=realN) for _ in range(agents_num)] # Upper bound on the Lipschitz constant of f
# LG_ca = [np.array([[1,0],[1,0],[0,0]], dtype=realN) for _ in range(agents_num)]# Upper bound on the Lipschitz constant of G

# def side_info_G_tight(dep_type_G):
#     # Side information 2. -> Vector field is independent of the position
#     nDepGnt = Dict(*depTypeG)
#     nDepGnt[(0,0)] = np.array([0,1],dtype=np.int64)
#     nDepGnt[(1,0)] = np.array([0,1],dtype=np.int64)
#     nDepGnt[(2,1)] = np.array([0,1],dtype=np.int64)

#     return nDepGnt


# nDepGnt_list = []


# for i in range(agents_num):
#     mid_G = side_info_G_tight(depTypeG)
#     nDepGnt_list.append(mid_G)


# # Encodes the knowled that G_{3,2} = 1
# @jit(nopython=True)
# def knownGfunTight(x_lb, x_ub, uknown=None):
#     res_lb = np.zeros((3,2),dtype=realN)
#     res_ub = np.zeros((3,2),dtype=realN)
#     res_lb[2,1] = 1
#     res_ub[2,1] = 1
#     return res_lb, res_ub

# over_approx_nodep_list = []
# over_approx_f0_list = []

# for agent_idx in range(agents_num):
#     # Build the overApprox for case (a) -> No dependency side information is given
#     overApprox_nodep = initOverApprox(Lf[agent_idx], LG[agent_idx],  Lfknown=None, LGknown=None, nvDepF=nDepF_list[agent_ind],
#             nvDepG=nDepGnt_list[agent_idx], bf=depTypebf , bG =depTypebG , bGf = depTypeGradF,
#             bGG=depTypeGradG, xTraj=agent_traj_list[agent_idx][0], xDotTraj=agent_traj_list[agent_idx][1], 
#             uTraj=agent_traj_list[agent_idx][2], useGronwall=True, verbose=False, Gknown=knownGfun)
    
#     over_approx_nodep_list.append(overApprox_nodep)
    
#     # Build the overApprox for case (c)
#     overApprox_f0 = initOverApprox(Lf_ca[agent_idx], LG_ca[agent_idx],  Lfknown=None, LGknown=None, nvDepF=nDepF_list[agent_idx],
#             nvDepG=nDepG_list[agent_idx], bf=depTypebf , bG =depTypebG , bGf = depTypeGradF,
#             bGG=depTypeGradG, xTraj=agent_traj_list[agent_idx][0], xDotTraj=agent_traj_list[agent_idx][1], 
#             uTraj=agent_traj_list[agent_idx][2], useGronwall=True, verbose=False, Gknown=knownGfunTight)
    
#     over_approx_f0_list.append(overApprox_f0)    
        
        
# # Define the perturbation sets, uncertain control signals, and derivatives for each agent
# agents_pert_lb = [np.array([-0.1, -0.01]) for _ in range(agents_num)]
# agents_pert_ub = [np.array([0.1, 0.01]) for _ in range(agents_num)]

# # @jit(nopython=True, parallel=False, fastmath=True)
# def uOverPert(agent_index, t_lb, t_ub):
#     pertU_lb = agents_pert_lb[agent_index]
#     pertU_ub = agents_pert_ub[agent_index]
#     x_lb = np.empty(2, dtype=realN)
#     x_ub = np.empty(2, dtype=realN)
#     if t_lb < t_end + (1.0 * sampling_time) - epsTolInt:
#         indx = int(t_lb / sampling_time)
#         x_lb[:] = rand_control[agent_index][indx, :]
#         x_ub[:] = rand_control[agent_index][indx, :]
#         return x_lb, x_ub
#     x_lb[0] = c_vmax_list[agent_index]
#     x_ub[0] = c_vmax_list[agent_index]
#     x_lb[1], x_ub[1] = cos_i(c_rot[agent_index] * (t_lb - t_end), c_rot[agent_index] * (t_ub - t_end))
#     x_lb[1], x_ub[1] = mul_i_scalar(x_lb[1], x_ub[1], c_wmax_list[agent_index])
#     return x_lb + pertU_lb, x_ub + pertU_ub

# # @jit(nopython=True, parallel=False, fastmath=True)
# def uOverDerPert(agent_index, t_lb, t_ub):
#     pertU_lb = agents_pert_lb[agent_index]
#     pertU_ub = agents_pert_ub[agent_index]
#     x_lb = np.zeros(2, dtype=realN)
#     x_ub = np.zeros(2, dtype=realN)
#     if t_lb < t_end + (1.0 * sampling_time) - epsTolInt:
#         return x_lb, x_ub
#     x_lb[1], x_ub[1] = sin_i(c_rot[agent_index] * (t_lb - t_end), c_rot[agent_index] * (t_ub - t_end))
#     x_lb[1], x_ub[1] = mul_i_scalar(x_lb[1], x_ub[1], -c_wmax_list[agent_index] * c_rot[agent_index])
#     return x_lb, x_ub

# dt_reach = 0.02
# repeat_val = int(sampling_time / dt_reach)
# nPoint = int((tVal[-1]) / dt_reach)
# tValOver = np.array([i * dt_reach for i in range(nPoint + 1)])

# # Discretize the perturbation
# nTile = 100
# v_tiling = np.linspace(agents_pert_lb[0][0], agents_pert_ub[0][0], nTile)
# w_tiling = np.linspace(agents_pert_lb[0][1], agents_pert_ub[0][1], nTile)

# def trueReachableSet(discreteTime, stateInit, agent_index):
#     """ Compute the true reachable set based on the Subdivion by nTile for a specific agent"""
#     res_lb = np.empty((discreteTime.shape[0], stateInit.shape[0]), dtype=realN)
#     res_ub = np.empty((discreteTime.shape[0], stateInit.shape[0]), dtype=realN)
#     for i in range(nTile):
#         def uFun(t):
#             u_t, _ = uOverPert(agent_index, t, t)  # Remove pertU_lb and pertU_ub here
#             return u_t.reshape(-1, 1)

#         _, traj, trajDot = synthTraj(fFun, GFun, uFun, stateInit, discreteTime, atol=1e-10, rtol=1e-10)
#         if i == 0:
#             res_lb = traj
#             res_ub = traj
#             continue
#         res_lb = np.minimum(res_lb, traj)
#         res_ub = np.maximum(res_ub, traj)
#     return res_lb, res_ub

# # Compute the true reachable sets for each agent
# reach_lb_list = []
# reach_ub_list = []

# for agent_index in range(agents_num):
#     reach_lb, reach_ub = trueReachableSet(tValOver, initial_states[agent_index], agent_index)
#     reach_lb_list.append(reach_lb)
#     reach_ub_list.append(reach_ub)

# # @jit(nopython=True, parallel=False, fastmath=True) #forceobj=True
# def DaTaReach(overApprox, x0_lb, x0_ub, t0, nPoint, dt, uOver, uDer, agent_index, lop_ind, tMeas,
#                 knownf=None, knownG=None, fGradKnown=None, GGradKnown=None):
#     """ Compute an over-approximation of the reachable set at time
#         t0, t0+dt...,t0 + nPoint*dt.

#     Parameters
#     ----------
#     :param x0 : Intial state
#     :param t0 : Initial time
#     :param nPoint : Number of point
#     :param dt : Integration time
#     :param uOver : interval extension of the control signal u
#     :param uDer : Interval extension of the derivative of the control signal u

#     Returns
#     -------
#     list
#         a list of different time at which the over-approximation is computed
#     list
#         a list of the over-approximation of the state at the above time
#     """
#     # Save the integration time
#     integTime = np.array([t0 + i*dt for i in range(nPoint+1)])
#     # Save the tube of over-approximation of the reachable set
#     x_lb = np.zeros((nPoint+1, x0_lb.shape[0]), realN)
#     x_ub = np.zeros((nPoint+1, x0_lb.shape[0]), realN)
#     # Store the initial point in the trajectory
#     x_lb[0,:] = x0_lb
#     x_ub[0,:] = x0_ub
#     # Constant to not compute everytime
#     dt_2 = (0.5* dt**2)
#     for i in range(1, nPoint+1):
# #         print('i in inner loop is', i)
#         # Fetch the previous over-approximation as the current uncertain state
#         lastX_lb = x_lb[i-1,:]
#         lastX_ub = x_ub[i-1,:]
#         # COmpute the control to apply at time t and the control range
#         # between t and t + dt --> Ut_lb = Ut_ub in this case
# #         print(integTime[i-1], integTime[i-1])
# #         print('uOver', uOver(agent_index,integTime[i-1], integTime[i-1]))
# #         Ut_lb, Ut_ub = uOver(0.0,integTime[i-1], integTime[i-1])
# #         Ut_lb, Ut_ub = uOver(agent_index, integTime[i-1], integTime[i-1])
#         Ut_lb, Ut_ub = uOver(agent_index, integTime[i-1], integTime[i-1])
    
# #         Ur_lb, Ur_ub = uOver(agent_index, integTime[i-1], integTime[i])
#         Ur_lb, Ur_ub = uOver(agent_index, integTime[i-1], integTime[i])
        
# #         print('after ut_lb', Ut_lb)
#         #Compute the a priori enclosure
#         rEncl_lb, rEncl_ub = fixpoint(overApprox, lastX_lb, lastX_ub,
#                                 dt, Ur_lb, Ur_ub, knownf, knownG)
# #         print('after rEncl_lb', rEncl_lb, rEncl_ub)
#         # Compute the function f(x_t) + G(x_t) u_t
#         hx_lb, hx_ub = add_i(
#                         *fover(overApprox, lastX_lb, lastX_ub, knownf),
#                         *mul_iMv(*Gover(overApprox, lastX_lb, lastX_ub, knownG),
#                                 Ut_lb, Ut_ub)
#                         )
#         # Compute G at the a priori enclosure rEncl for efficiency
#         GEncl = Gover(overApprox, rEncl_lb, rEncl_ub, knownG)
#         # COmpite f(rEncl) + G(rEncl)* u_{t, t+dt}
#         hr = add_i(
#                 *fover(overApprox,rEncl_lb, rEncl_ub, knownf),
#                 *mul_iMv(*GEncl, Ur_lb, Ur_ub)
#                 )
#         # Obtain the approximation of the Jacobian of f
#         Jf_lb, Jf_ub = overApprox.Jf_lb, overApprox.Jf_ub
#         # Add the Jacobian of knownf if given
#         if fGradKnown is not None:
#             Jfx_lb, Jfx_ub = fGradKnown(rEncl_lb, rEncl_ub)
#             Jf_lb += Jfx_lb
#             Jf_ub += Jfx_ub
#         # Obtain the approximation of the Jacobian of G
#         JG_lb, JG_ub = overApprox.JG_lb, overApprox.JG_ub
#         # Add the Jacobian of knownG if given
#         if GGradKnown is not None:
#             JGx_lb, JGx_ub = GGradKnown(rEncl_lb, rEncl_ub)
#             JG_lb += JGx_lb
#             JG_ub += JGx_ub
#         # Compute the second order term (Jf + Jg Ur) * (hr)
#         s_lb, s_ub = mul_iMv(
#                         *add_i( Jf_lb, Jf_ub ,
#                                 *mul_iTv(JG_lb, JG_ub, Ur_lb, Ur_ub)
#                                 ),
#                         *hr
#                     )
#         # Compute the second order term G(rEncl) * \dot{Ur}
#         sx_lb, sx_ub = mul_iMv(*GEncl,
#                                 *uDer(agent_index, integTime[i-1], integTime[i])
#                                 )
#         x_lb[i,:] = x_lb[i-1,:] + hx_lb * dt + (s_lb + sx_lb) * dt_2
#         x_ub[i,:] = x_ub[i-1,:] + hx_ub * dt + (s_ub + sx_ub) * dt_2
# #         print('here')
#     return integTime, x_lb, x_ub



# # @jit(nopython=True, parallel=False, fastmath=True)
# def fixpoint(overApprox, x_lb, x_ub, dt, uOver_lb, uOver_ub,
#              knownf, knownG, hOver=None, betaValCoeff=-1):
#     """ Compute an a priori enclosure, i.e. a loose over-approximation of
#         the state for all time between t and  t+dt, that ensures the existence
#         of a solution to the unknown dynamical system. The fixpoint
#         (solution of the Picard Linderloof operator) using either the recursive
#         approach or the Gronwall method developed in the paper
#     """
#     if hOver is None:
#         hVal = add_i(*fover(overApprox, x_lb, x_ub, knownf),
#                         *mul_iMv(*Gover(overApprox, x_lb, x_ub, knownG),
#                                 uOver_lb, uOver_ub)
#                     )
#     else:
#         hVal = hOver

#     if overApprox.useGronwall:
#         if betaValCoeff <= 0:
#             betaVal = getCoeffGronwall(overApprox, dt, uOver_lb, uOver_ub)
#         else:
#             betaVal = betaValCoeff
#         hValAbs = abs_i(*hVal)
#         maxVal = np.max(hValAbs) * betaVal
#         r_lb, r_ub = x_lb - maxVal, x_ub + maxVal
#     else:
#         r_lb, r_ub = add_i(x_lb, x_ub, *mul_iv_0c(*hVal, dt))
#     #for l in range(overApprox.maxFixpointIteration):
#     while True:
#         hVal = add_i(*fover(overApprox, r_lb, r_ub, knownf),
#                         *mul_iMv(*Gover(overApprox, r_lb, r_ub, knownG),
#                                 uOver_lb, uOver_ub)
#                     )
#         newX_lb, newX_ub = add_i(x_lb, x_ub, *mul_iv_0c(*hVal, dt))
#         if overApprox.useGronwall:
#             r_lb, r_ub = newX_lb, newX_ub
#             break
#         isIn = True
#         for i in prange(overApprox.nS):
#             if not contains_i(newX_lb[i], newX_ub[i], r_lb[i], r_ub[i]):
#                 widR = r_ub[i] - r_lb[i]
#                 if widR < overApprox.zeroDiameter:
#                     maxR = np.maximum(np.abs(r_lb[i]), np.abs(r_ub[i]))
#                     radAdd = overApprox.widenZeroInterval \
#                                 if maxR <= overApprox.zeroDiameter \
#                                 else maxR * overApprox.fixpointWidenCoeff
#                 else:
#                     radAdd = widR * overApprox.fixpointWidenCoeff
#                 r_lb[i] -= radAdd
#                 r_ub[i] += radAdd
#                 isIn = False
#         if isIn:
#             r_lb, r_ub = newX_lb, newX_ub
#             break
#     return r_lb, r_ub

# # @jit(nopython=True, parallel=False, fastmath=True)
# def getCoeffGronwall(overApprox, dt, uRange_lb, uRange_ub):
#     """ Compute the gronwall coefficient used in the computation of
#         the fixpoint enclosure. Si = Ri + getCOeff() abs(h)
#     """
#     abs_u = abs_i(uRange_lb, uRange_ub)
#     absu_sumLip =  np.empty(overApprox.nS, dtype=realN)
#     for i in prange(overApprox.nS):
#         t_var = 0.0
#         for j in range(overApprox.nC):
#             t_var += (overApprox.LG[i,j]+overApprox.LGknown[i,j]) * abs_u[j]
#         absu_sumLip[i] = t_var

#     vecL = overApprox.Lf + overApprox.Lfknown + absu_sumLip
#     betaVal = np.sqrt(np.dot(vecL, vecL))
#     tempVal = np.sqrt(overApprox.nS)*dt*betaVal
#     assert tempVal < 1
#     return dt / (1-tempVal)


# # from DaTaReachControl import DaTaReach

# def reachSet(overApprox, funF_list=None, funG_list=None):
#     """ Compute an over-approximation of the reachable set at discrete times t_i for multiple agents"""
#     num_agents = len(initial_states)  # Number of agents
    
#     # Initialize arrays to store results for all agents
#     res_lb_list = []
#     res_ub_list = []
    
#     for agent_index in range(num_agents):
#         res_lb = np.empty((tValOver.shape[0], initial_states[0].shape[0]), dtype=realN)
#         res_ub = np.empty((tValOver.shape[0], initial_states[0].shape[0]), dtype=realN)
#         res_lb[0, :] = initial_states[agent_index]
#         res_ub[0, :] = initial_states[agent_index]
        
#         for lop_ind in range(agent_traj_list[agent_index][2].shape[0]):
# #             print('loop is', lop_ind)
#             curr_x = initial_states[agent_index]
#             curr_u = agent_traj_list[agent_index][2][lop_ind, :]
            
# #             temp, x_lb, x_ub = DaTaReach(
# #                 over_approx_list[agent_index],
# #                 curr_x,
# #                 curr_x,
# #                 tMeas[i],
# #                 repeat_val,
# #                 dt_reach,
# #                 uOverPert(agent_index, tMeas[i], tMeas[i]),
# #                 uOverDerPert(agent_index, tMeas[i], tMeas[i]),
# #                 knownf=funF_list[agent_index] if funF_list else None,
# #                 knownG=funG_list[agent_index] if funG_list else None,
# #             )
#             temp, x_lb, x_ub = DaTaReach(
#                 over_approx_list[agent_index],
#                 curr_x,
#                 curr_x,
#                 tMeas[lop_ind],
#                 repeat_val,
#                 dt_reach,
#                 uOverPert,
#                 uOverDerPert,
#                 agent_index,
#                 lop_ind, tMeas,
#                 knownf=funF_list[agent_index] if funF_list else None,
#                 knownG=funG_list[agent_index] if funG_list else None
#             )
#             for p in range(repeat_val):
#                 res_lb[lop_ind * repeat_val + p + 1, :] = x_lb[p + 1, :]
#                 res_ub[lop_ind * repeat_val + p + 1, :] = x_ub[p + 1, :]
        
#         _, x_lb, x_ub = DaTaReach(
#             over_approx_list[agent_index],
#             initial_states[agent_index],
#             initial_states[agent_index],
#             t_end + sampling_time,
#             tValOver.shape[0] - 1 - repeat_val * agent_traj_list[agent_index][2].shape[0],
#             dt_reach,
#             uOverPert,
#             uOverDerPert,
#             agent_index,
#             lop_ind, tMeas,
#             knownf=funF_list[agent_index] if funF_list else None,
#             knownG=funG_list[agent_index] if funG_list else None,
#         )
        
#         for p in range(x_lb.shape[0] - 1):
#             res_lb[repeat_val * agent_traj_list[agent_index][2].shape[0] + p + 1, :] = x_lb[p + 1, :]
#             res_ub[repeat_val * agent_traj_list[agent_index][2].shape[0] + p + 1, :] = x_ub[p + 1, :]
        
#         # Append results for the current agent to the list
#         res_lb_list.append(res_lb)
#         res_ub_list.append(res_ub)
    
#     return res_lb_list, res_ub_list

# # Define lists for funF and funG for each agent
# funF_list = [None] * agents_num  # You can replace None with your actual functions
# funG_list = [knownGfun] * agents_num  # Assuming knownGfun is the same for all agents

# # Launch it once for numba to cache the necessary functions
# for agent_ind in range(agents_num):
#     _, _ = reachSet(over_approx_list[agent_ind], funF_list, funG_list)














# import numpy as np
from numpy import float64 as realN
from numba import jit
from numba.typed import Dict
import matplotlib.pyplot as plt


# # Import our Interval module and related arithmetic operations
from DaTaReachControl.interval import *

# # Import the ODE solver functions
from DaTaReachControl import generateTraj, synthNextState, synthTraj, synthTraj_multi



# # fOver and Gover compute the over-approximations \mathrm{f} and \mathrm{G} defined in the differential inclusion
from DaTaReachControl import initOverApprox, fover, Gover

# # Custom type that helps to provide the side information
from DaTaReachControl import depTypeF, depTypeG, depTypeGradF, depTypeGradG
from DaTaReachControl import depTypebf, depTypebG
from DaTaReachControl import DaTaControl

# np.random.seed(42)
# # Import interval functions
# # from .interval import Interval

# # Define your input parameters as intervals
# dt = 0.05
# # nS = over_approx_list[0].nS
# nS = 2

# # nC = over_approx_list[0].nC
# nC = 2

# Lf = np.array([0.01, 0.01, 0.01], dtype=realN)
# LG = np.array([[1.1,0],[1.1,0],[0,0.01]], dtype=realN)


# # Lf = over_approx_list[0].Lf
# # LG = over_approx_list[0].LG
# U_lb = np.array([-3, -np.pi])
# U_ub = np.array([3, np.pi])
# Q = np.eye(nS)  # Identity matri
# S = np.random.rand(nS, nC)
# R = np.eye(nC)  # Identity matri
# q = np.zeros(nS)
# r = np.zeros(nC)


# OPTIMISTIC_GRB = 0 # optimistic problem using Gurobi
# IDEALISTIC_GRB = 1 # Idealistic problem using Gurobi
# IDEALISTIC_APG = 2 # Idealistic problem using Approximated proximal
# # params_int = (IDEALISTIC_GRB, 0.7, 0.7, 0.7, 1e-8)
# params_int = (IDEALISTIC_GRB, 0.7, 0.7, 0.7)

# # Initialize other parameters as needed

# # Create an instance of the DaTaControl class
# # data_control = DaTaControl(dt, Lf, LG, U_lb, U_ub, Q, S, R, q, r)
# data_control = DaTaControl(dt, Lf, LG, U_lb, U_ub, params=params_int)

# # data_control.
# # Define your current state and current state derivative as intervals
# # currX = np.array([0.13, 0.3, 0.2])  # A 4-element interval
# # currXdot = np.array([0.1, 0.2, 0.4])  # A 4-element interval

# currX = np.array([-2, -2, -np.pi])  # A 4-element interval
# currXdot = np.array([0.3, -0.2, 0.1])  # A 4-element interval
# print('prior to call')
# # Call the DaTaControl instance to obtain the optimal control
# optimal_control = data_control(currX, currXdot)
# print(optimal_control)

# tval = np.arange(0, 2, 0.1)
# opt_u_vec = []
# x_traj_list = []
# for i in range(len(tval)):
#     print('iteration', i)
#     if np.abs(currX[0] - 0.0) <= 1e-1 and np.abs(currX[1] - 0.0) <= 1e-1:
#         print('inside currX loop', currX[0])
#         break
#     optimal_control = data_control(currX, currXdot)
#     print('outside currX loop', currX[0])
#     print('diff currX is', np.abs(currX[0] - 0.0))
#     print('length is', len(optimal_control))
#     if len(optimal_control) > 2:
#         optimal_control_1, x_traj, xdot_traj = data_control(currX, currXdot)
#         currX = x_traj[-1]
#         x_traj_list.append(x_traj)
#         print('xtraj out', currX)
#         currXdot = xdot_traj[-1]
#         opt_u_vec.append(optimal_control_1)
#     elif len(optimal_control) == 2:
#         optimal_control_1 = data_control(currX, currXdot)
#         opt_u_vec.append(optimal_control_1)
#     # print('opt control is', optimal_control)
#     # print('x traj is', x_traj)
#     # print('x dot is', xdot_traj)
#     print('control 1 length is', len(optimal_control_1))
    
#     # currX = x_traj
#     # currXdot = xdot_traj
# print('opt u ', opt_u_vec)
# # plt.plot(np.array(opt_u_vec, dtype=np.float64))
# plt.plot(x_traj)

# plt.show()
# print('opt control is', optimal_control)



np.random.seed(42)
# Import interval functions
# from .interval import Interval

# Define your input parameters as intervals
dt = 0.05

agents_num = 4

Lf = [np.array([0.01, 0.01, 0.01], dtype=realN) for _ in range(agents_num)]
LG = [np.array([[1.1,0],[1.1,0],[0,0.01]], dtype=realN) for _ in range(agents_num)]


# Lf = over_approx_list[0].Lf
# LG = over_approx_list[0].LG
U_lb = [np.array([-3, -np.pi]) for _ in range(agents_num)]
U_ub = [np.array([3, np.pi]) for _ in range(agents_num)]


OPTIMISTIC_GRB = 0 # optimistic problem using Gurobi
IDEALISTIC_GRB = 1 # Idealistic problem using Gurobi
IDEALISTIC_APG = 2 # Idealistic problem using Approximated proximal
# params_int = (IDEALISTIC_GRB, 0.7, 0.7, 0.7, 1e-8)
params_int = (IDEALISTIC_GRB, 0.7, 0.7, 0.7)

# Initialize other parameters as needed

# Create an instance of the DaTaControl class
# data_control = DaTaControl(dt, Lf, LG, U_lb, U_ub, Q, S, R, q, r)


currX_list = [np.array([-2, -2, -np.pi]) for _ in range(agents_num)]
currXdot_list = [np.array([0.3, -0.2, 0.1]) for _ in range(agents_num)]

data_control_list = [[] for _ in range(agents_num)]
optimal_control_list = [[] for _ in range(agents_num)]

tval = np.arange(0, 2, 0.1)

opt_u_vec_list = [[] for _ in range(agents_num)]
x_traj_list = [[] for _ in range(agents_num)]


for agent_ind in range(agents_num):

    data_control_list[agent_ind] = DaTaControl(dt, Lf[agent_ind], LG[agent_ind],
                                                   U_lb[agent_ind], 
                                                   U_ub[agent_ind], params=params_int)

# data_control.
# Define your current state and current state derivative as intervals
# currX = np.array([0.13, 0.3, 0.2])  # A 4-element interval
# currXdot = np.array([0.1, 0.2, 0.4])  # A 4-element interval
 
    print('prior to call')
    # Call the DaTaControl instance to obtain the optimal control
    optimal_control_list[agent_ind] = data_control_list[agent_ind](currX_list[agent_ind], currXdot_list[agent_ind])
    print(optimal_control_list[agent_ind])


    opt_u_vec_temp = []
    x_traj_temp_list = []
    for i in range(len(tval)):
        print('iteration', i)
        if np.abs(currX_list[agent_ind][0] - 0.0) <= 1e-1 and np.abs(currX_list[agent_ind][1] - 0.0) <= 1e-1:
            print('inside currX loop', currX_list[agent_ind][0])
            break
        optimal_control_list[agent_ind] = data_control_list[agent_ind](currX_list[agent_ind],
                                                                        currXdot_list[agent_ind])
        print('outside currX loop', currX_list[agent_ind])
        # print('diff currX is', np.abs(currX[0] - 0.0))
        # print('length is', len(optimal_control))
        if len(optimal_control_list[agent_ind]) > 2:
            optimal_control_temp, x_traj_temp, xdot_traj_temp = data_control_list[agent_ind](
                                                                        currX_list[agent_ind],
                                                                        currXdot_list[agent_ind])
            currX_list[agent_ind] = x_traj_temp[-1]
            x_traj_temp_list.append(x_traj_temp)
            print('xtraj out', currX_list[agent_ind])
            currXdot_list[agent_ind] = xdot_traj_temp[-1]
            opt_u_vec_temp.append(optimal_control_temp)

        elif len(optimal_control_list[agent_ind]) == 2:
            optimal_control_temp = data_control_list[agent_ind](
                                                            currX_list[agent_ind],
                                                            currXdot_list[agent_ind])
            opt_u_vec_temp.append(optimal_control_temp)
        # print('opt control is', optimal_control)
        # print('x traj is', x_traj)
        # print('x dot is', xdot_traj)
    opt_u_vec_list[agent_ind] = opt_u_vec_temp
    x_traj_list[agent_ind] = x_traj_temp_list
    print('control 1 length is', len(opt_u_vec_list))
    
    # currX = x_traj
    # currXdot = xdot_traj
print('opt u ', opt_u_vec_list[0])
# plt.plot(np.array(opt_u_vec, dtype=np.float64))
plt.plot(x_traj_list[0][0])

plt.show()
print('opt control is', optimal_control_list[0])