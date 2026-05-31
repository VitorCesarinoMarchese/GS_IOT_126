package models

import "time"

const (
	HazardFire         = "Fire"
	HazardSmoke        = "Smoke"
	HazardNone         = "None"
	HazardSmokeAndFire = "Smoke and Fire"

	RiskLow    = "low"
	RiskMedium = "medium"
	RiskHigh   = "high"
)

var AllowedHazardStatuses = []string{
	HazardFire,
	HazardSmoke,
	HazardNone,
	HazardSmokeAndFire,
}

var AllowedRiskLevels = []string{
	RiskLow,
	RiskMedium,
	RiskHigh,
}

type Detection struct {
	ID             int64     `json:"id"`
	DeviceID       string    `json:"deviceId"`
	HazardStatus   string    `json:"hazardStatus"`
	RiskLevel      string    `json:"riskLevel"`
	Confidence     *float64  `json:"confidence"`
	Brightness     float64   `json:"brightness"`
	Contrast       float64   `json:"contrast"`
	BlurScore      *float64  `json:"blurScore"`
	SmokeScore     float64   `json:"smokeScore"`
	FireScore      float64   `json:"fireScore"`
	RedOrangeRatio *float64  `json:"redOrangeRatio"`
	EdgeDensity    *float64  `json:"edgeDensity"`
	FrameSource    string    `json:"frameSource"`
	ModelProvider  string    `json:"modelProvider"`
	ImagePath      *string   `json:"imagePath"`
	CreatedAt      time.Time `json:"createdAt"`
}

type CreateDetectionRequest struct {
	DeviceID       string     `json:"deviceId"`
	HazardStatus   string     `json:"hazardStatus"`
	RiskLevel      string     `json:"riskLevel"`
	Confidence     *float64   `json:"confidence"`
	Brightness     *float64   `json:"brightness"`
	Contrast       *float64   `json:"contrast"`
	BlurScore      *float64   `json:"blurScore"`
	SmokeScore     *float64   `json:"smokeScore"`
	FireScore      *float64   `json:"fireScore"`
	RedOrangeRatio *float64   `json:"redOrangeRatio"`
	EdgeDensity    *float64   `json:"edgeDensity"`
	FrameSource    string     `json:"frameSource"`
	ModelProvider  string     `json:"modelProvider"`
	ImagePath      *string    `json:"imagePath"`
	CapturedAt     *time.Time `json:"capturedAt"`
}

type CountSummary struct {
	Key          string `json:"key"`
	RiskLevel    string `json:"riskLevel,omitempty"`
	HazardStatus string `json:"hazardStatus,omitempty"`
	Count        int    `json:"count"`
}

type MetricsSummary struct {
	AverageBrightness     float64 `json:"averageBrightness"`
	AverageContrast       float64 `json:"averageContrast"`
	AverageBlurScore      float64 `json:"averageBlurScore"`
	AverageSmokeScore     float64 `json:"averageSmokeScore"`
	AverageFireScore      float64 `json:"averageFireScore"`
	AverageRedOrangeRatio float64 `json:"averageRedOrangeRatio"`
	AverageEdgeDensity    float64 `json:"averageEdgeDensity"`
	Count                 int     `json:"count"`
}

func IsValidHazardStatus(status string) bool {
	for _, allowed := range AllowedHazardStatuses {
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
	if request.HazardStatus == "" {
		errors["hazardStatus"] = "hazardStatus is required"
	} else if !IsValidHazardStatus(request.HazardStatus) {
		errors["hazardStatus"] = "hazardStatus must be Fire, Smoke, None, or Smoke and Fire"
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
	if request.SmokeScore == nil {
		errors["smokeScore"] = "smokeScore is required"
	}
	if request.FireScore == nil {
		errors["fireScore"] = "fireScore is required"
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
		DeviceID:       request.DeviceID,
		HazardStatus:   request.HazardStatus,
		RiskLevel:      request.RiskLevel,
		Confidence:     request.Confidence,
		Brightness:     valueOrZero(request.Brightness),
		Contrast:       valueOrZero(request.Contrast),
		BlurScore:      request.BlurScore,
		SmokeScore:     valueOrZero(request.SmokeScore),
		FireScore:      valueOrZero(request.FireScore),
		RedOrangeRatio: request.RedOrangeRatio,
		EdgeDensity:    request.EdgeDensity,
		FrameSource:    request.FrameSource,
		ModelProvider:  request.ModelProvider,
		ImagePath:      request.ImagePath,
		CreatedAt:      createdAt,
	}
}

func valueOrZero(value *float64) float64 {
	if value == nil {
		return 0
	}
	return *value
}
