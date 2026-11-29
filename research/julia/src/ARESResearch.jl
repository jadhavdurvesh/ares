module ARESResearch
export mean_stability, variance_stability, correlation, summarize_world
function mean_stability(values::AbstractVector{<:Real})
 isempty(values) && return 0.0
 return sum(values)/length(values)
end
function variance_stability(values::AbstractVector{<:Real})
 length(values)<2 && return 0.0
 μ=mean_stability(values)
 return sum((x-μ)^2 for x in values)/(length(values)-1)
end
function correlation(x::AbstractVector{<:Real},y::AbstractVector{<:Real})
 length(x)==length(y) || throw(ArgumentError("series lengths must match"))
 length(x)<2 && return 0.0
 sx=sqrt(variance_stability(x)); sy=sqrt(variance_stability(y))
 (sx==0 || sy==0) && return 0.0
 μx=mean_stability(x); μy=mean_stability(y)
 return sum((x[i]-μx)*(y[i]-μy) for i in eachindex(x,y))/((length(x)-1)*sx*sy)
end
function summarize_world(observations::AbstractVector{<:Real})
 return (count=length(observations),mean=mean_stability(observations),variance=variance_stability(observations),minimum=isempty(observations) ? 0.0 : minimum(observations),maximum=isempty(observations) ? 0.0 : maximum(observations))
end
end
