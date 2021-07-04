/*
 * Copyright (c) 2021 Rico Studio
 * All rights reserved.
 * License: BSD-0
 * author: Rico Jia
 */
#ifndef __PARTICLE_FILTER_HPP__
#define __PARTICLE_FILTER_HPP__

#include <vector>
#include <condition_variable>
#include <utility>

namespace Filter{

  class Particle_Filter{
    public:

      /**
      * @brief: Constructor for particle filter
      * @param: ranges - upper and lower ranges limits of each state. 
      */
      Particle_Filter(const std::vector<std::pair<double, double>>& ranges); 
      template <typename T>
      void observation_ready_broadcast(); 
    private:
      struct State;       
      const std::vector<double> observation_; 
      std::condition_variable cv_; 
      std::function<void(const std::vector<double>&)> calc_observation_; 
  }; 
}
#endif /* end of include guard: __PARTICLE_FILTER_HPP__ */
