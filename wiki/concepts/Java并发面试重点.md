---
title: Java并发面试重点
type: concept
tags: [Java, 并发, 校招, 面试, JMM, 线程池]
sources:
  - 面试八股文系列（interview-guide）
---

# Java并发面试重点

## 一句话定义

Java 并发面试的主线是**多线程怎么安全地共享和修改数据**：从线程模型、内存可见性，到锁、CAS、线程池和并发容器，一层层往下问。

## 详细说明

### 高频题单

1. 进程与线程的区别；各自的状态、通信方式。⭐⭐⭐⭐⭐
2. 创建线程的方式、优缺点，能写出代码。⭐⭐⭐⭐
3. 死锁的产生条件、如何避免。⭐⭐⭐⭐⭐
4. 并发编程三大特性：原子性、可见性、有序性。⭐⭐⭐⭐
5. `synchronized` 的锁升级流程。⭐⭐⭐⭐⭐
6. `volatile` 的作用；与 `synchronized` 的区别。⭐⭐⭐⭐⭐
7. JMM（Java 内存模型）与 happens-before 原则。⭐⭐⭐⭐⭐
8. `ThreadLocal` 的原理、内存泄漏与清理。⭐⭐⭐⭐
9. 线程池的种类、参数、执行流程、拒绝策略、线程数设置。⭐⭐⭐⭐⭐
10. `ReentrantLock` 与 AQS。⭐⭐⭐⭐⭐
11. 乐观锁与悲观锁的区别。⭐⭐⭐⭐⭐
12. CAS 的原理、ABA 问题与解决办法；`Atomic` 原子类。⭐⭐⭐⭐⭐

### 答题主线

#### 线程与锁

- 线程是 CPU 调度的基本单位，进程是资源分配的基本单位；线程共享进程的堆和方法区，栈和程序计数器私有。
- `synchronized` 是 JVM 层面的互斥锁，JDK 6 之后有偏向锁、轻量级锁、重量级锁的升级路径；锁升级是为了减少无竞争场景的开销。
- `ReentrantLock` 是 JDK 层面的可重入锁，基于 AQS；支持公平/非公平、可中断、超时、多条件变量。

#### JMM 与可见性

- JMM 规定线程如何通过主内存和工作内存交互；`volatile` 保证可见性和有序性，不保证复合操作的原子性。
- happens-before 是判断数据是否存在竞争的核心规则：程序顺序、监视器锁、`volatile`、线程启动/终止、传递性等。
- `synchronized` 和 `volatile` 都能提供可见性，但前者还能提供互斥。

#### CAS 与原子类

- CAS 包含内存值、预期值、新值三个操作数；失败就重试，属于乐观锁。
- ABA 问题：值从 A 改成 B 又改回 A，CAS 察觉不到；可以用版本号或 `AtomicStampedReference` 解决。
- `AtomicInteger` 等原子类基于 `volatile` + CAS；高并发下大量失败重试会增加 CPU 开销，必要时用 `LongAdder`。

#### 线程池

- 核心参数：核心线程数、最大线程数、空闲存活时间、时间单位、工作队列、线程工厂、拒绝策略。
- 执行流程：核心线程未满 → 创建核心线程；核心线程满 → 入队；队列满 → 创建非核心线程；达到最大线程数 → 拒绝策略。
- 线程数设置：CPU 密集型接近核数 + 1；I/O 密集型可更大，但要以压测为准，不能背公式。
- 不要用 `Executors` 的无界队列工厂方法，容易 OOM；建议手动 `ThreadPoolExecutor`。

### 系统学习路径

1. 多线程基础：线程创建、状态、`synchronized`、`volatile`、JMM、happens-before。
2. 原子类与 CAS：`AtomicInteger`、`AtomicReference`、ABA、自旋与阻塞。
3. 锁与同步器：`ReentrantLock`、`Condition`、AQS、读写锁。
4. 同步工具：`Semaphore`、`CountDownLatch`、`CyclicBarrier`、`Phaser`。
5. 并发容器：`ConcurrentHashMap`、`BlockingQueue`、`CopyOnWriteArrayList`。
6. 线程池与异步：`ThreadPoolExecutor`、`Future`、`CompletableFuture`、`ForkJoinPool`。

### 资料

- 《Java 并发实现原理：JDK 源码剖析》：适合从源码理解锁、AQS、线程池。
- JUC 并发编程课程：适合需要理论和实践结合的人。
- [JavaGuide](https://github.com/Snailclimb/JavaGuide)：并发部分的系统中文资料。

## 相关概念

- [[Java基础面试重点]]
- [[JVM面试重点]]
- [[操作系统面试重点]]
- [[校招面试八股文]]
- [[校招后端面试准备路线]]

## 出现的来源

- [[面试八股文系列（interview-guide）]]
