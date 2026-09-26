\# Vehicle Damage Assessment



A computer vision application for detecting damaged vehicle components from images and estimating repair costs. The system uses a YOLOv8 object detection model trained on a vehicle damage dataset and provides an interactive Streamlit interface for inference.



\## Overview



Manual vehicle damage inspection can be time-consuming and requires the identification of individual damaged components before repair costs can be estimated.



This project automates the initial inspection step by:



1\. Accepting a vehicle image from the user.

2\. Detecting damaged vehicle components using YOLOv8.

3\. Localizing detections using bounding boxes.

4\. Identifying the detected components.

5\. Mapping detected components to predefined repair-cost estimates.

6\. Displaying the annotated image and estimated total repair cost through a Streamlit application.



The current implementation is intended as a prototype for automated vehicle inspection and insurance/workshop assistance.



\## Project Architecture



```text

Input Vehicle Image

&#x20;       |

&#x20;       v

&#x20;  YOLOv8 Model

&#x20;       |

&#x20;       v

Object Detection

&#x20;       |

&#x20;       +-------------------+

&#x20;       |                   |

&#x20;       v                   v

Detected Component     Confidence Score

&#x20;       |

&#x20;       v

Repair Cost Mapping

&#x20;       |

&#x20;       v

Total Estimated Cost

&#x20;       |

&#x20;       v

Streamlit Interfaceaf

