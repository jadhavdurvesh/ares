using Test
include("..","src","ARESResearch.jl")
using .ARESResearch
@test mean_stability([10,20,30]) == 20
@test variance_stability([10,20,30]) == 100
@test correlation([1,2,3],[2,4,6]) ≈ 1
@test summarize_world(Float64[]).count == 0
