#include <cutlass/detail/sm103_blockscaled_layout.hpp>
#include <set>
#include <iostream>
#include <cstdlib>
int main(int argc,char** argv) {
    const int k=std::atoi(argv[1]), batches=std::atoi(argv[2]);
    const auto shape=cute::make_shape(128,256,k,batches);
    using C=cutlass::detail::Sm103BlockScaledConfig<16>;
    const auto a=C::tile_atom_to_shape_SFA(shape), b=C::tile_atom_to_shape_SFB(shape);
    for (int side=0; side<2; ++side) {
        const auto &layout=side?b:a;
        std::set<int> touched; const int n=side?256:128;
        for(int l=0;l<batches;++l) for(int i=0;i<n;++i) for(int j=0;j<k;++j) {
            int got=layout(cute::make_coord(i,j,l));
            int groups=(k+63)/64;
            int expected=l*(n/128)*groups*512+((i/128)*groups+j/64)*512
                +16*(i%8)+128*((i%32)/8)+4*((i%128)/32)+(j%64)/16;
            if (got!=expected) return 3;
            touched.insert(got);
        }
        std::cout << "K=" << k << " batch=" << batches << " side=" << side << " touched=" << touched.size()
                  << " capacity=" << cute::size(cute::filter_zeros(layout))
                  << " stride=" << layout(cute::make_coord(0,0,1)) << "\n";
    }
}
