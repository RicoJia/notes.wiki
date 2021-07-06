/*
 * Copyright (c) 2021 Rico Studio
 * All rights reserved.
 * License: BSD-0
 * author: Rico Jia
 */
/** @file */
#ifndef __PARTICLE_FILTER_HPP__
#define __PARTICLE_FILTER_HPP__

#include <vector>
#include <deque>
#include <condition_variable>
#include <utility>
#include <functional>

namespace Filter{

  class Particle_Filter{
    public:

      /**
      * @brief: Constructor for particle filter
      * @param: ranges - upper and lower ranges limits of each state. 
      */
      Particle_Filter(const std::vector<std::pair<double, double>>& ranges, const unsigned int particle_num); 

      /**
      * @brief: Function for the user to inform the observation is ready. Then we call user's calc_observation_cb_ to evaluate observation likelyhood. 
      */
      void observation_ready_broadcast() const; 

      /**
      * @brief: Register function for calc_observation callback. See Particle_Filter::calc_observation_cb_
      * @param: Callable with signature double (const std::vector<double>&). 
      */
      void register_observation_callback(std::function<double (const std::vector<double>&)>); 

      /**
      * @brief: Register function for send_relief callback. See Particle_Filter::send_belief_cb_
      * @param: Callable with signature void (const std::vector<double>&). 
      */
      void register_belief_callback(std::function<void(const std::vector<double>&)>); 

      /**
      * @brief: Main function that contains the main prediction-corrrection loop. 
      * @notes: std::runtime_error will be thrown if callbacks are not attached. 
      */
      void run(); 
    private:
      struct State{
        std::vector<double> state_vec;
        double weight;
      };
      std::vector<State> states_;
      std::condition_variable observation_ready_; 

      //The callable takes in the state prediction before an observation, and returns the likelihood of observation given the state observation.
      std::function<void(const std::vector<double>&)> calc_observation_cb_; 

      //The callable takes in the final state estimate (belief), and stores it or does whatever.
      std::function<void(const std::vector<double>&)> send_belief_cb_; 
  }; 
}
#endif /* end of include guard: __PARTICLE_FILTER_HPP__ */
