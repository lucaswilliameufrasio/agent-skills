---
name: scroll-restoration
description: >-
  Restore scroll on back and start new links at the top. Covers Flutter,
  native iOS and Android, Expo, SvelteKit, Nuxt, Vue, and Laravel. Use when
  a list jumps to the top, or for PageStorageKey, scrollBehavior, or
  /scroll-restoration.
---

# Restore scroll position

The user left a list, opened something, and came back. They should still be
looking at the same item. A new forward navigation starts at the top, or at
the URL hash.

Filters, the selected tab, and the selected item are part of the same place.
Persist those in the route (or the platform's equivalent), as
`user-experience-design` already requires. This skill is only the scroll
offset.

## Look before changing code

Answer these from the running screen, then change one thing:

1. **Which element scrolls?** Window restoration does nothing when a layout
   box is `height: 100%` with `overflow: auto`, or when a list scrolls inside
   the page. Name that element.
2. **Does the previous view stay mounted?** A pushed route that stays in the
   stack keeps its scroll on its own. A view that is disposed needs the
   platform's storage. A tab body swapped with a conditional is disposed.
3. **Does "back" pop history?** Pushing the previous place again
   (`router.push`, `goto`, `Navigator.push`, Expo `router.push`,
   `navController.navigate`, `Livewire.navigate`) is a new visit and starts
   at the top. Pop.
4. **Is there more than one scroller?** Each list that must remember its
   place gets its own stable id. A nested scroller must not share the outer
   list's id.

Use the platform mechanism below. Add a hand-rolled scroll listener only
after that mechanism misses for the reason you found. Read the version this
repository has before copying an attribute that was renamed between majors.

## Flutter

`Navigator.push` / `pop` keeps the previous route mounted, so its scroll
survives. It is lost when the scrollable is recreated: a tab switch that
disposes the page, a new `Key` every build, or a `ScrollController()`
constructed inside `build`.

Routes already provide `PageStorage`. Do not wrap the app in another one
unless the pages live outside a route. `ScrollController.keepScrollOffset`
defaults to true and writes the offset into that storage.

Give each scrollable that must survive recreation its own `PageStorageKey`.
The value must be stable for the life of that list (a route name, a tab id).
A new object, `UniqueKey`, or a value that changes every build cannot be
found again. When one route has several scrollables, each key must be unique.
A nested scrollable that should not remember its place gets
`keepScrollOffset: false` on its controller, or its own key. Otherwise it
shares the ancestor key and the offsets fight.

```dart
ListView(
  key: const PageStorageKey<String>('orders'),
  children: items,
)
```

Create a `ScrollController` in `initState` and `dispose` it. Do not allocate
one in `build`.

`IndexedStack` keeps every child's `State`, so the offset survives a bottom
bar without extra work. A `switch` on the tab index that returns a different
widget disposes the previous tab. Keep the pages mounted (`IndexedStack`)
instead of adding a mixin to a widget that is no longer in the tree.

`TabBarView`, `PageView`, and lazy list children do dispose off-screen
pages. Keep those alive with `AutomaticKeepAliveClientMixin`.
`super.build(context)` is the first line of `build`. Call
`updateKeepAlive()` when `wantKeepAlive` changes.

```dart
class OrdersPageState extends State<OrdersPage>
    with AutomaticKeepAliveClientMixin {
  @override
  bool get wantKeepAlive => true;

  @override
  Widget build(BuildContext context) {
    super.build(context);
    return ListView(
      key: const PageStorageKey<String>('orders'),
      children: widget.items,
    );
  }
}
```

## Native iOS and Android

### SwiftUI

A `NavigationStack` push keeps the previous view. Its scroll survives a pop
while that view's state lives. A `TabView` that keeps each tab's view does
too. A `switch` that replaces the view drops the offset.

Bind the position to state owned above that switch. Rows need stable ids.
Prefer an item id. An edge or a raw point resets when the content size
changes. Pop the path. Pushing the previous screen again starts at the top.

```swift
@State private var position = ScrollPosition(idType: Item.ID.self)

ScrollView {
    LazyVStack {
        ForEach(items) { item in
            ItemRow(item: item)
        }
    }
    .scrollTargetLayout()
}
.scrollPosition($position)
```

### UIKit

A view controller left on `UINavigationController` keeps its `UIScrollView`
offset. Pop with `popViewController`. Do not push a new copy of the list.
Do not call `reloadData()` from `viewWillAppear` when that rebuild clamps
the offset. A scroll view the system should restore needs a stable view id.

### Jetpack Compose

`rememberLazyListState()` saves the index and offset with the back stack
entry. `popBackStack()` restores it. `navigate` to the previous route is a
new entry and starts at the top.

```kotlin
val listState = rememberLazyListState()
LazyColumn(state = listState) {
    items(items, key = { it.id }) { item -> Row(item) }
}
```

A `when (tab)` that removes the list from composition drops that state. Hold
one `LazyListState` per tab above the `when`, or give each tab its own back
stack entry. Use `LazyListState.Saver` with `rememberSaveable` only when the
list leaves composition and the back stack entry will not restore it. Save
the index and offset, not the row models. If rows change height after the
list returns, the restored index lands on the wrong place. Give late content
a fixed slot.

### Android views

A `RecyclerView` with a stable id participates in hierarchy state saving.
Restore after the adapter is set. If the view is destroyed outside that
save, keep `layoutManager.onSaveInstanceState()` and apply it once the new
layout manager exists.

## Expo and React Native

A native stack keeps the previous screen mounted. `FlatList` and `ScrollView`
then keep their offset across `router.back()` or `navigation.goBack()`. Do
not add an offset cache for that case.

The offset is lost when the screen leaves the tree: the navigator unmounts
inactive screens (`inactiveBehavior: 'unmount'` on React Navigation 8, or
`detachInactiveScreens` on an older native stack), a tab renders one child
with a conditional, the list `key` changes, or the in-app back pushes the
previous href.

On the web build, Expo Router follows browser history. A native "keep the
screen mounted" fix does not apply there. Use the window and overflow rules
from the web sections.

Read the Expo SDK in the project before importing navigation. Expo Router 56
and later do not use `@react-navigation/*`. Those imports live under
`expo-router/react-navigation`. An older SDK still uses the React Navigation
packages. Do not mix them.

`keyExtractor` must be stable. `maintainVisibleContentPosition` keeps rows
still when items are inserted above the viewport. It does not restore a
screen that was unmounted. If a mounted screen still jumps to the top on
back on iOS, check `scrollsToTop` and the installed `react-native-screens`
before storing offsets by hand.

## Nuxt and Vue Router

Nuxt 3 and 4 already restore the window on back and forward, scroll a new
page to the top, honor hashes, honor `definePageMeta({ scrollToTop })`, and
wait until the page has finished loading before scrolling. Leave that
default in place.

`scrollBehavior` is a function. It does not belong in `nuxt.config`.
`router.options` there only accepts JSON-serializable fields.
`scrollBehaviorType` (`'auto'` or `'smooth'`) is the config knob for hash
scrolling. Respect `prefers-reduced-motion` before setting `'smooth'`.

Customize only when the default is the wrong behavior for this app, in
`app/router.options.ts` (`RouterConfig` from `@nuxt/schema`). If the project
already has a router options file elsewhere, edit that file. Do not add a
second one. An override must keep all of the following, which the default
already does:

- `savedPosition` on popstate (back and forward, including `router.back()`
  and `router.go(-1)`)
- `{ el: to.hash }` when the target has a hash
- `false` when `to.meta.scrollToTop` is false, when the path did not change,
  and on the first load when the browser already restored the position
- waiting until the page is ready, and skipping the scroll if a later
  navigation has already replaced this one

A function that only returns `savedPosition || { top: 0 }` deletes the hash,
`scrollToTop`, and the transition wait.

Vue Router 4 and 5 (Vue 3, an app that is not Nuxt) have no such default.
Set `scrollBehavior` on `createRouter`. Positions are `{ top, left }`.

```ts
scrollBehavior(to, from, savedPosition) {
  if (savedPosition) {
    return savedPosition
  }
  if (to.hash) {
    return { el: to.hash }
  }
  return { top: 0, left: 0 }
}
```

`savedPosition` is set only for a history pop. An in-app back control calls
`router.back()` or `router.go(-1)`. `router.push` of the previous path is a
new visit and starts at the top.

`<KeepAlive>` around `<RouterView>` (or `<NuxtPage keepalive>`) keeps the
page instance. Use it when the page holds state the router does not store.
It is not required for ordinary window restoration.

When the scrolling element is not the window, the router's saved position is
the wrong number. Save and restore that element's `scrollTop`, and return
`false` from `scrollBehavior` so the router does not also move the window.
Restore after the list has its height. A fixed `setTimeout` is not that
wait.

## SvelteKit

SvelteKit restores window scroll on back and forward. Leave it. Do not call
`disableScrollHandling()` to rebuild that behavior.

An in-app back control pops history (`history.back()`). `goto(previousUrl)`
is a new navigation and goes to the top.

`goto` options were renamed between majors. Read the `@sveltejs/kit` version
this repo has. Kit 2 keeps the current position with `noScroll: true` and
`data-sveltekit-noscroll`. Kit 3 keeps it with `reset: false` and
`data-sveltekit-reset="false"`. The default `reset: true` scrolls to the top.
Those flags only affect that navigation. They do not restore the page the
user is returning to.

`scroll-behavior: smooth` on `html` can stop a forward navigation from
reaching the top. Check that before replacing the router.

When a layout element scrolls instead of the window, use the snapshot API
that this version documents for `+page.svelte` and `+layout.svelte`. Kit 2
uses `export const snapshot = { capture, restore }` from the route file. A
later release calls `snapshot()` from `$app/navigation` during init. Capture
the element's `scrollTop`. Restore it once the element exists. The value
must be JSON-serializable. Do not add a `sessionStorage` listener beside
snapshot.

## Laravel

Use the navigation this app already has. The three mechanisms below do not
substitute for each other.

### Blade, full page loads

The browser restores the window on back and starts a new document at the
top. Leave `history.scrollRestoration` on `auto`. A layout where `main` is
the scroller is invisible to that restore. Mark that element with the
Livewire or Inertia mechanism below, matching how the app navigates. A hash
in the URL is the browser's job.

### Livewire `wire:navigate`

A new visit scrolls the window to the top. Back and forward restore it. Do
not add a `livewire:navigated` listener that forces the window to `0` or
copies `scrollTop` onto `body`. That replaces the built-in restore.

An overflow element that must keep its place is persisted and marked. Read
the installed major. Livewire 4 uses `wire:navigate:scroll` on the scroller
inside `@persist`. Livewire 3 used `wire:scroll` for that job. Pagination
inside a component does not go through `wire:navigate`. Move that list on
purpose when the page of results changes.

```blade
@persist('sidebar')
    <div class="overflow-y-scroll" wire:navigate:scroll>
        {{-- Livewire 4. On Livewire 3 the attribute is wire:scroll. --}}
    </div>
@endpersist
```

### Inertia

Inertia resets the document, and every element marked `scroll-region`, to
the top on a new visit. Back and forward restore those positions from
history. `preserveScroll: true` on a visit keeps the current scroll. Use it
for a filter or a validation error, not as the back button. An in-app back
control pops history. A fresh visit to the previous URL starts at the top.

```html
<div class="overflow-y-auto" scroll-region>
```

Import `router` and `Link` from the adapter this app already uses. A region
inside a page that remounts after `preserveState: false` can miss the
restore. Put a shell that should survive, such as a sidebar, outside the
page component.

## Any other stack

Do not paste one stack's snippet into another. Read the scroll API for the
version this repository uses, then apply the same contract: pop restores the
element that actually scrolled, a new visit starts at the top or the hash,
and each list has a stable id. Desktop toolkits usually key scroll state by
widget id. A new id on every frame forgets the offset. A conditional that
unmounts a panel forgets it too.

## Prove it

On the running app, with a list long enough to scroll:

- Scroll down, open an item, come back with the platform back and with the
  in-app back. The same item is in view both times. On a phone, include the
  system back gesture.
- Switch tabs, or leave and return to a nested navigator, and the offset is
  still there.
- Open a different list from a link. It starts at the top.
- A hash link lands on the target.
- A nested scroller did not steal or reset the outer offset.
- If the list loads after navigation, the restore happens after the rows
  exist, and a fast second navigation does not apply the first offset.

Say which element scrolls and which platform mechanism you used. If you
could not run the app, say that.
