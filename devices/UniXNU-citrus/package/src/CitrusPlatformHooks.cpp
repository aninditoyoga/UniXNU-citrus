// Optional platform hooks consumed by UniXNU's generic ArmCpu component.
// Citrus has no Sheng display, sleep-state, or GPU scheduler integration.
#include <stdint.h>

extern "C" {
void *arm64_platform_sleep_hook = nullptr;
void *arm64_platform_idle_enter_hook = nullptr;
void *arm64_platform_idle_resume_hook = nullptr;
volatile uint32_t native_legacy_panel_off = 0;
volatile uint32_t sheng_system_sleeping = 0;

bool sheng_sched_has_active_gpu_render(void) {
    return false;
}
}
