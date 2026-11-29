#include <algorithm>
#include <cmath>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
struct Edge { std::size_t a,b; double trust,tension,trade; };
class RelationshipGraph {
 std::size_t nodes_; std::vector<Edge> edges_;
 public:
 explicit RelationshipGraph(std::size_t n):nodes_(n){}
 void add(Edge e){if(e.a>=nodes_||e.b>=nodes_||e.a==e.b)throw std::invalid_argument("invalid graph edge");for(double v:{e.trust,e.tension,e.trade})if(!std::isfinite(v)||v<0||v>100)throw std::invalid_argument("edge metrics must be in [0,100]");edges_.push_back(e);}
 double weighted_degree(std::size_t node)const{if(node>=nodes_)throw std::out_of_range("unknown node");double total=0;for(const auto&e:edges_)if(e.a==node||e.b==node)total+=e.trust*.45+(100-e.tension)*.35+e.trade*.20;return total;}
 double exposure(std::size_t node)const{if(nodes_<=1)return 0;return std::clamp(weighted_degree(node)/(nodes_-1),0.0,100.0);}
 std::size_t size()const{return nodes_;}
};
int main(int argc,char**argv){
 if(argc>1&&std::string(argv[1])=="--self-test"){RelationshipGraph g(3);g.add({0,1,80,20,60});g.add({1,2,50,40,30});if(g.weighted_degree(0)<70||g.exposure(2)<0) return 1;std::cout<<"ARES relationship graph self-test passed\n";return 0;}
 std::cout<<"ARES ATLAS native graph analytics kernel\n";return 0;
}
