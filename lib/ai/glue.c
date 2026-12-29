/* glue.c - ai_plan and ai_tune for JavaScript. It cannot hand a C function over, so the worth of a plan is an import. */
#include "ai.h"

long worth(const ai_byte *plan, ai_byte length);
static long ask(const ai_byte *plan, ai_byte length, void *game) {
  return game ? 0 : worth(plan, length);
}

AiPlan js_plan;
ai_byte js_next(void) {
  return ai_plan(&js_plan, ask, 0);
}

AiTune js_tune;
AiSeen js_seen[2048];
void js_clear(void) {
  js_tune.seen = js_seen;
  ai_tune_clear(&js_tune);
}
void js_learn(ai_byte score) {
  ai_tune_learn(&js_tune, score);
}
void js_best(void) {
  ai_tune_best(&js_tune);
}
