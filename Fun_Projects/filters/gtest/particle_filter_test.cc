#include <iostream>
#include <memory>
#include "gtest/gtest.h"
#include "particle_filter.hpp"

class ParticleFilterTest : public testing::Test{
  protected:
    std::unique_ptr<Filter::Particle_Filter> pf_; 
    void SetUp() override {
// std::pair<double, double> p (1.0, 20.0); 
      pf_ = std::make_unique<Filter::Particle_Filter>(
        std::vector<std::pair<double, double>>{}, 
        10
      );
    }
    void TearDown(){
    }
}; 

TEST(ParticleFilterTest, InitializationTest)
{
    EXPECT_EQ(1, 1);
}

int main(int argc, char **argv)
{
    ::testing::InitGoogleTest(&argc,argv);
    return RUN_ALL_TESTS();
}

