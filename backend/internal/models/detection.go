package models

import "time"

const (
	VisibilityClear              = "clear"
	VisibilityLowLight           = "low_light"
	VisibilityDustyOrSmoky       = "dusty_or_smoky"
	VisibilityCriticalVisibility = "critical_visibility"

	RiskLow    = "low"
	RiskMedium = "medium"
	RiskHigh   = "high"
)

var AllowedVisibilityStatuses = []string{
	VisibilityClear,
	VisibilityLowLight,
	VisibilityDustyOrSmoky,
	VisibilityCriticalVisibility,
}

var AllowedRiskLevels = []string{
	RiskLow,
	RiskMedium,
	RiskHigh,
}

type Detection struct {
	ID               int64     `json:"id"`
	DeviceID         string    `json:"deviceId"`
	VisibilityStatus string    `json:"visibilityStatus"`
	RiskLevel        string    `json:"riskLevel"`
	Confidence       *float64  `json:"confidence"`
	Brightness       float64   `json:"brightness"`
	Contrast         float64   `json:"contrast"`
	BlurScore        *float64  `json:"blurScore"`
	DustScore        float64   `json:"dustScore"`
	EdgeDensity      *float64  `json:"edgeDensity"`
	FrameSource      string    `json:"frameSource"`
	ModelProvider    string    `json:"modelProvider"`
	ImagePath        *string   `json:"imagePath"`
	CreatedAt        time.Time `json:"createdAt"`
}

type CreateDetectionRequest struct {
	DeviceID         string     `json:"deviceId"`
	VisibilityStatus string     `json:"visibilityStatus"`
	RiskLevel        string     `json:"riskLevel"`
	Confidence       *float64   `json:"confidence"`
	Brightness       *float64   `json:"brightness"`
	Contrast         *float64   `json:"contrast"`
	BlurScore        *float64   `json:"blurScore"`
	DustScore        *float64   `json:"dustScore"`
	EdgeDensity      *float64   `json:"edgeDensity"`
	FrameSource      string     `json:"frameSource"`
	ModelProvider    string     `json:"modelProvider"`
	ImagePath        *string    `json:"imagePath"`
	CapturedAt       *time.Time `json:"capturedAt"`
}

type CountSummary struct {
	Key              string `json:"key"`
	RiskLevel        string `json:"riskLevel,omitempty"`
	VisibilityStatus string `json:"visibilityStatus,omitempty"`
	Count            int    `json:"count"`
}

type MetricsSummary struct {
	AverageBrightness  float64 `json:"averageBrightness"`
	AverageContrast    float64 `json:"averageContrast"`
	AverageBlurScore   float64 `json:"averageBlurScore"`
	AverageDustScore   float64 `json:"averageDustScore"`
	AverageEdgeDensity float64 `json:"averageEdgeDensity"`
	Count              int     `json:"count"`
}

func IsValidVisibilityStatus(status string) bool {
	for _, allowed := range AllowedVisibilityStatuses {
		if status == allowed {
			return true
		}
	}
	return false
}

func IsValidRiskLevel(level string) bool {
	for _, allowed := range AllowedRiskLevels {
		if level == allowed {
			return true
		}
	}
	return false
}

func (request CreateDetectionRequest) Validate() map[string]string {
	errors := map[string]string{}

	if request.DeviceID == "" {
		errors["deviceId"] = "deviceId is required"
	}
	if request.VisibilityStatus == "" {
		errors["visibilityStatus"] = "visibilityStatus is required"
	} else if !IsValidVisibilityStatus(request.VisibilityStatus) {
		errors["visibilityStatus"] = "visibilityStatus must be clear, low_light, dusty_or_smoky, or critical_visibility"
	}
	if request.RiskLevel == "" {
		errors["riskLevel"] = "riskLevel is required"
	} else if !IsValidRiskLevel(request.RiskLevel) {
		errors["riskLevel"] = "riskLevel must be low, medium, or high"
	}
	if request.Brightness == nil {
		errors["brightness"] = "brightness is required"
	}
	if request.Contrast == nil {
		errors["contrast"] = "contrast is required"
	}
	if request.DustScore == nil {
		errors["dustScore"] = "dustScore is required"
	}
	if request.FrameSource == "" {
		errors["frameSource"] = "frameSource is required"
	}
	if request.ModelProvider == "" {
		errors["modelProvider"] = "modelProvider is required"
	}
	return errors
}

func (request CreateDetectionRequest) ToDetection(now time.Time) Detection {
	createdAt := now.UTC()
	if request.CapturedAt != nil {
		createdAt = request.CapturedAt.UTC()
	}

	return Detection{
		DeviceID:         request.DeviceID,
		VisibilityStatus: request.VisibilityStatus,
		RiskLevel:        request.RiskLevel,
		Confidence:       request.Confidence,
		Brightness:       valueOrZero(request.Brightness),
		Contrast:         valueOrZero(request.Contrast),
		BlurScore:        request.BlurScore,
		DustScore:        valueOrZero(request.DustScore),
		EdgeDensity:      request.EdgeDensity,
		FrameSource:      request.FrameSource,
		ModelProvider:    request.ModelProvider,
		ImagePath:        request.ImagePath,
		CreatedAt:        createdAt,
	}
}

func valueOrZero(value *float64) float64 {
	if value == nil {
		return 0
	}
	return *value
}
