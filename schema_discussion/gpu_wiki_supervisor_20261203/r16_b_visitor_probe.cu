#include <cutlass/numeric_conversion.h>
#include <cutlass/epilogue/fusion/sm90_visitor_tma_warpspecialized.hpp>
struct SourceOp { struct SharedStorage {}; struct Params {}; struct Arguments {}; };
struct OutputOp : SourceOp {};
using namespace cute;
using namespace cutlass::epilogue::fusion;
#if defined(RUNTIME_EDGE)
using Edges = tuple<seq<>, int>;
#elif defined(BAD_RANK) || defined(SINGLE_NODE)
using Edges = tuple<seq<>>;
#else
using Edges = tuple<seq<>, seq<0>>;
#endif
#if defined(SINGLE_NODE)
using Visitor = Sm90TopologicalVisitor<float, Edges, SourceOp>;
#else
using Visitor = Sm90TopologicalVisitor<float, Edges, SourceOp, OutputOp>;
#endif
static_assert(sizeof(Visitor) > 0);
