module ARESResearch
export mean_stability

"""Mean of stability observations from a simulation experiment."""
function mean_stability(values::Vector{<:Real})
    isempty(values) && return 0.0
    return sum(values) / length(values)
end

end
