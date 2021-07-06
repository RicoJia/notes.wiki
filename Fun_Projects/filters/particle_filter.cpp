/** @file */
#include "particle_filter.hpp"
#include <random>
#include <exception>

namespace Filter{
  Particle_Filter::Particle_Filter(const std::vector<std::pair<double, double>>& ranges, const unsigned int particle_num): 
    states_(std::vector<State>(particle_num))

  {
    // generate N evenly distributed states for each state vec, N = ranges.size() 
    for (unsigned int state_i = 0; state_i < ranges.size(); ++state_i){
      std::random_device rd; //Will be used to obtain a seed for the random number engine
      std::mt19937 gen(rd()); //Standard mersenne_twister_engine seeded with rd()
      std::uniform_int_distribution<> distribution (ranges.at(state_i).first, ranges.at(state_i).second);
      for (unsigned int i = 0; i < particle_num; ++i){
        states_.at(i).state_vec.emplace_back(distribution(gen)); 
        states_.at(i).weight = 1.0/particle_num; 
      }
    }
  }

  void Particle_Filter::register_observation_callback(std::function<double (const std::vector<double>&)> calc_observation_cb){
    calc_observation_cb_ = calc_observation_cb; 
  }

  void Particle_Filter::register_belief_callback(std::function<void (const std::vector<double>&)> send_belief_cb){
    send_belief_cb_ = send_belief_cb;  
  }

  void Particle_Filter::run(){
    if (calc_observation_cb_ == nullptr){
      throw std::runtime_error("calc_observation_cb_ has not been attached. Particle Filter not running"); 
    }

    if (send_belief_cb_ == nullptr){
      throw std::runtime_error("send_belief_cb_ has not been attached. Particle Filter not running");
    }

  }

}
