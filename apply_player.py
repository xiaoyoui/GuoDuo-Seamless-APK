import pathlib, sys
p = pathlib.Path("/tmp/upstream/app/src/main/java/me/rrmm/guoduo/ui/PlayerScreen.kt")
s = p.read_text(encoding="utf-8")
def rep(old, new):
    global s
    if old not in s:
        print("MISS:", old[:60]); sys.exit(1)
    s = s.replace(old, new, 1)

rep("import androidx.compose.ui.graphics.asImageBitmap\nimport androidx.compose.ui.platform.LocalConfiguration",
    "import androidx.compose.ui.graphics.asImageBitmap\nimport androidx.compose.ui.graphics.ImageBitmap\nimport androidx.compose.ui.platform.LocalConfiguration")

rep("    var switching by remember { mutableStateOf(false) }\n",
    "    var switching by remember { mutableStateOf(false) }\n"
    "    /** 无感切到列表里的某一集：自动接下一集、上/下滑、选集面板、换季都走这里 */\n"
    "    fun jumpTo(index: Int) {\n"
    "        val target = itemsLatest.getOrNull(index) ?: return\n"
    "        if (holder.current?.key == target.key) {\n"
    "            if (pager.currentPage != index) scope.launch { pager.scrollToPage(index) }\n"
    "            return\n"
    "        }\n"
    "        val from = holder.current\n"
    "        val image = if (from != null && holder.firstFrame) holder.captureHeldFrame() else null\n"
    "        holder.held = if (image != null) PlayerHolder.HeldFrame(image, holder.aspect, from!!.key, target.key) else null\n"
    "        scope.launch {\n"
    "            if (holder.current?.key != target.key) holder.play(target)\n"
    "            val shown = itemsLatest.indexOfFirst { it.key == target.key }.let { if (it >= 0) it else index }\n"
    "            if (pager.currentPage != shown) pager.scrollToPage(shown)\n"
    "        }\n"
    "    }\n")

rep("                    holder.playNext(target)\n                    pager.scrollToPage(next)",
    "                    jumpTo(next)")

rep("            else -> scope.launch { pager.animateScrollToPage(to) }", "            else -> jumpTo(to)")
rep("        if (series) scope.launch { pager.scrollToPage(index) } else item?.let { onPlayEpisode(it, index) }",
    "        if (series) jumpTo(index) else item?.let { onPlayEpisode(it, index) }")

rep("        VideoArea(items, pager, ui, series, console, onBack, detail, episodes, topBar)",
    "        VideoArea(items, pager, ui, series, console, onBack, detail, episodes, topBar = topBar, onNext = { step(1) }, onPrevious = { step(-1) })")

rep("    onBack: () -> Unit, onDetail: () -> Unit, onEpisodes: () -> Unit, topBar: (@Composable () -> Unit)?,\n) {",
    "    onBack: () -> Unit, onDetail: () -> Unit, onEpisodes: () -> Unit, topBar: (@Composable () -> Unit)?,\n    onNext: () -> Unit = {}, onPrevious: () -> Unit = {},\n) {")
rep("VerticalPager(state = pager, modifier = Modifier.fillMaxSize(), key = { items[it].key }, beyondViewportPageCount = 1, userScrollEnabled = !ui.twoFingers) { page ->",
    "// 翻页不再跟手拖：集与集之间瞬间切换，避免拖动时把下一页封面滑出来\n        VerticalPager(state = pager, modifier = Modifier.fillMaxSize(), key = { items[it].key }, beyondViewportPageCount = 1, userScrollEnabled = false) { page ->")
# 2.3.0 给 VideoPage 加了 infoHeight（弹幕避让剧名区）：锚点带上它
rep("                VideoPage(item, ui, console, infoHeight, onBack, onDetail, onEpisodes)",
    "                VideoPage(item, ui, console, infoHeight, onBack, onDetail, onEpisodes, onNext, onPrevious)")

rep("private fun VideoPage(item: PlayItem, ui: PlayerUi, console: Boolean, infoHeight: Int, onBack: () -> Unit, onDetail: () -> Unit, onEpisodes: () -> Unit) {",
    "private fun VideoPage(item: PlayItem, ui: PlayerUi, console: Boolean, infoHeight: Int, onBack: () -> Unit, onDetail: () -> Unit, onEpisodes: () -> Unit, onNext: () -> Unit = {}, onPrevious: () -> Unit = {}) {")
rep("    val episodes by rememberUpdatedState(onEpisodes)\n    BoxWithConstraints(",
    "    val episodes by rememberUpdatedState(onEpisodes)\n    val nextEp by rememberUpdatedState(onNext)\n    val prevEp by rememberUpdatedState(onPrevious)\n    BoxWithConstraints(")
rep("                    onSeekEnd = { ui.seekEnd(it) },\n                    onTwoSwipe = {",
    "                    onSeekEnd = { ui.seekEnd(it) },\n                    // 单指上 / 下滑：越过阈值就直接无感切下一集 / 上一集（不把下一页封面拖出来）\n                    onVerticalSwipe = { up -> if (up) nextEp() else prevEp() },\n                    onTwoSwipe = {")

rep("        // 首帧出来之前垫封面，不闪黑。正在播的这一屏等 0.4 秒还没出画面才垫：预加载命中几十毫秒就出画面，不必闪一下封面\n        var slow by remember(item.key, isCurrent) { mutableStateOf(!isCurrent) }\n        if (isCurrent) LaunchedEffect(item.key) { delay(400); slow = true }",
    "        // 首帧出来之前一律黑屏（不画封面）：正在播的这一屏等 0.6 秒还没出画面也只显示转圈\n        var slow by remember(item.key, isCurrent) { mutableStateOf(false) }\n        if (isCurrent) LaunchedEffect(item.key) { delay(600); slow = true }")
rep("        } else if (!isCurrent || (!holder.firstFrame && slow)) Cover(item.cover, Modifier.fillMaxSize(), requestWidthPx = 720, scale = ContentScale.Fit)\n",
    "        }\n")

p.write_text(s, encoding="utf-8")
print("PlayerScreen.kt patched OK, chars", len(s))
